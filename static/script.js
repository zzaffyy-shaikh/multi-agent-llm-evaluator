async function sendQuery() {
    const inputField = document.getElementById('queryInput');
    const sendButton = document.getElementById('sendButton');
    const responseArea = document.getElementById('responseArea');
    const metricsArea = document.getElementById('metricsArea');

    const query = inputField.value.trim();
    if (!query) return;

    // UI Updates: Disable input, show loading
    inputField.disabled = true;
    sendButton.disabled = true;

    // Add User Message
    addMessage('User', query, 'user');

    // Show loading indicator
    const loadingId = 'loading-' + Date.now();
    const loadingHtml = `
        <div id="${loadingId}" class="message ai">
            <span class="message-label">AI Agent</span>
            <div class="loading">
                <div class="dot-flashing"></div>
                Thinking...
            </div>
        </div>
    `;
    responseArea.insertAdjacentHTML('beforeend', loadingHtml);
    scrollToBottom();

    try {
        const response = await fetch('/api/rag', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query: query })
        });

        const data = await response.json();

        // Remove loading
        document.getElementById(loadingId).remove();

        // Add AI Response
        if (data.answer) {
            addMessage('RAG System', data.answer, 'ai');
        } else {
            addMessage('Error', 'No answer received.', 'ai');
        }

        // Update Metrics
        updateMetrics(data);

    } catch (err) {
        document.getElementById(loadingId).remove();
        addMessage('System Error', err.toString(), 'ai');
    } finally {
        // Re-enable input
        inputField.disabled = false;
        sendButton.disabled = false;
        inputField.value = '';
        inputField.focus();
        scrollToBottom();
    }
}

function addMessage(role, text, type) {
    const responseArea = document.getElementById('responseArea');
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${type}`;
    msgDiv.innerHTML = `
        <span class="message-label">${role}</span>
        <div class="message-content">${formatText(text)}</div>
    `;
    responseArea.appendChild(msgDiv);
}

function updateMetrics(data) {
    const metricsArea = document.getElementById('metricsArea');
    let html = '';

    // 1. Judge Agent (Faithfulness, Relevance, etc.)
    if (data.judge) {
        // Format the JSON object nicely
        const judgeContent = formatJSON(data.judge);
        html += createMetricCard('Judge Agent Evaluation', judgeContent);
    }

    // 2. Evaluator Metrics (BLEU, ROUGE if available)
    if (data.metrics && Object.keys(data.metrics).length > 0) {
        const metricsContent = formatJSON(data.metrics);
        html += createMetricCard('Accuracy Metrics (BLEU/ROUGE)', metricsContent);
    }

    // 3. Retrieved Context
    if (data.context) {
        html += createMetricCard('Retrieved Context', data.context);
    }

    if (html === '') {
        html = '<p style="color: var(--text-secondary); font-size: 0.9rem;">No metrics available for this query.</p>';
    }

    metricsArea.innerHTML = html;
}

function formatJSON(obj) {
    // Pretty print JSON with some HTML formatting
    let str = JSON.stringify(obj, null, 2);
    // Optional: make keys bold
    return str.replace(/"([^"]+)":/g, '<b>$1:</b>');
}

function createMetricCard(title, value) {
    return `
        <div class="metric-card">
            <div class="metric-title">${title}</div>
            <div class="metric-value">${value}</div>
        </div>
    `;
}

function formatText(text) {
    // Simple formatter to preserve newlines and basic styling
    return text.replace(/\n/g, '<br>');
}

function scrollToBottom() {
    const responseArea = document.getElementById('responseArea');
    responseArea.scrollTop = responseArea.scrollHeight;
}

// Allow Enter key to submit
document.getElementById('queryInput').addEventListener('keypress', function (e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendQuery();
    }
});

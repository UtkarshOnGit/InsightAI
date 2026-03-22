(function () {
    // 1. Get the script tag to extract the API key
    const scripts = document.getElementsByTagName("script");
    const currentScript = scripts[scripts.length - 1];
    
    const apiKey = currentScript.getAttribute("data-api-key");
    const baseUrl = currentScript.getAttribute("data-base-url") || "http://localhost:8000";

    if (!apiKey) {
        console.error("InsightAI Widget: Missing data-api-key attribute.");
        return;
    }

    // 2. Create the floating container
    const container = document.createElement("div");
    container.style.position = "fixed";
    container.style.bottom = "20px";
    container.style.right = "20px";
    container.style.zIndex = "999999";
    container.style.display = "flex";
    container.style.flexDirection = "column";
    container.style.alignItems = "flex-end";

    // 3. Create the iframe (Hidden by default)
    const iframe = document.createElement("iframe");
    iframe.src = `${baseUrl}/static/widget.html?api_key=${apiKey}&base_url=${baseUrl}`;
    iframe.style.width = "350px";
    iframe.style.height = "520px";
    iframe.style.border = "none";
    iframe.style.borderRadius = "12px";
    iframe.style.boxShadow = "0 8px 24px rgba(0,0,0,0.15)";
    iframe.style.display = "none";
    iframe.style.marginBottom = "15px";
    iframe.style.backgroundColor = "white";

    // 4. Create the toggle button
    const button = document.createElement("button");
    button.innerText = "💬 Chat with us";
    button.style.padding = "14px 24px";
    button.style.backgroundColor = "#2563eb";
    button.style.color = "white";
    button.style.border = "none";
    button.style.borderRadius = "50px";
    button.style.cursor = "pointer";
    button.style.boxShadow = "0 4px 12px rgba(0,0,0,0.15)";
    button.style.fontSize = "16px";
    button.style.fontWeight = "bold";
    button.style.transition = "transform 0.2s ease";

    button.onmouseover = () => button.style.transform = "scale(1.05)";
    button.onmouseout = () => button.style.transform = "scale(1)";

    let isOpen = false;
    button.onclick = () => {
        isOpen = !isOpen;
        iframe.style.display = isOpen ? "block" : "none";
        button.innerText = isOpen ? "✖ Close" : "💬 Chat with us";
    };

    container.appendChild(iframe);
    container.appendChild(button);
    document.body.appendChild(container);
})();
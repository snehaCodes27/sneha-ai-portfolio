function addMessage(sender, text) {
    const chat = document.getElementById("chatbox");
    const div = document.createElement("div");
    div.className = sender;
    div.innerText = text;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}

function speak(text) {
    const speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-US";
    window.speechSynthesis.speak(speech);
}

async function sendMessage() {
    const input = document.getElementById("input");
    const msg = input.value;
    if (!msg) return;

    addMessage("user", msg);

    const res = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({message: msg})
    });

    const data = await res.json();
    addMessage("bot", data.reply);
    speak(data.reply);

    input.value = "";
}

function startVoice() {
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.lang = "en-US";

    recognition.onresult = function(event) {
        document.getElementById("input").value = event.results[0][0].transcript;
        sendMessage();
    };

    recognition.start();
}
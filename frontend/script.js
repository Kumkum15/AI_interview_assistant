let recognition;
let silenceTimer = null;
let isListening = false;

async function startInterview() {

    document.getElementById("status").innerText = "AI is speaking...";

    const stream = await navigator.mediaDevices.getUserMedia({ video: true });
    document.getElementById("camera").srcObject = stream;

    const response = await fetch("/start", { method: "POST" });
    const data = await response.json();

    playAudio(data.audio, data.finished);
}

function setupRecognition() {

    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    recognition = new SpeechRecognition();

    recognition.continuous = true;
    recognition.interimResults = true;

    recognition.onresult = function (event) {

        let transcript = "";

        for (let i = 0; i < event.results.length; i++) {
            transcript += event.results[i][0].transcript;
        }

        if (silenceTimer) clearTimeout(silenceTimer);

        silenceTimer = setTimeout(() => {
            recognition.stop();
            isListening = false;
            sendAnswer(transcript);
        }, 3000);
    };

    recognition.onend = function () {
        if (isListening) {
            recognition.start();
        }
    };
}

async function sendAnswer(transcript) {

    document.getElementById("status").innerText = "AI is analyzing your response...";

    const response = await fetch("/answer", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ answer: transcript })
    });

    const data = await response.json();

    playAudio(data.audio, data.finished);
}

function playAudio(audioUrl, finished) {

    const audio = new Audio(audioUrl);

    audio.onended = () => {

        if (finished) {
            document.getElementById("status").innerText =
                "Interview completed. Our team will connect with you.";
            return;
        }

        document.getElementById("status").innerText = "Listening...";

        if (!recognition) {
            setupRecognition();
        }

        isListening = true;
        recognition.start();
    };

    audio.play().catch(err => console.log(err));
}
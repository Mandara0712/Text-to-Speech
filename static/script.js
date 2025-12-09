const apiBaseUrl = window.location.origin;

// Simple front-end guard: if not logged in, send back to login page.
if (!localStorage.getItem("tts_logged_in")) {
    window.location.href = "/";
}

const textInput = document.getElementById("text-input");
const languageSelect = document.getElementById("language");
const voiceGenderSelect = document.getElementById("voice-gender");
const rateInput = document.getElementById("rate");
const volumeInput = document.getElementById("volume");
const synthesizeBtn = document.getElementById("synthesize-btn");
const statusSpan = document.getElementById("status");
const audioPlayer = document.getElementById("audio-player");
const downloadLink = document.getElementById("download-link");

async function synthesize() {
    const text = textInput.value.trim();
    if (!text) {
        statusSpan.textContent = "Enter some text first.";
        return;
    }

    statusSpan.textContent = "Generating speech...";
    synthesizeBtn.disabled = true;

    try {
        const payload = {
            text,
            language: languageSelect.value,
            voice_gender: voiceGenderSelect.value,
            rate: parseInt(rateInput.value, 10),
            volume: parseFloat(volumeInput.value)
        };

        const response = await fetch(`${apiBaseUrl}/tts`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            statusSpan.textContent = "Error from server.";
            return;
        }

        const blob = await response.blob();
        if (blob.type.startsWith("application/json")) {
            const textData = await blob.text();
            try {
                const json = JSON.parse(textData);
                statusSpan.textContent = json.error || "Failed to generate speech.";
            } catch {
                statusSpan.textContent = "Failed to generate speech.";
            }
            return;
        }

        const url = URL.createObjectURL(blob);
        audioPlayer.src = url;
        audioPlayer.play();

        downloadLink.href = url;
        downloadLink.style.display = "inline-block";
        statusSpan.textContent = "Done.";
    } catch (err) {
        statusSpan.textContent = "Request failed.";
    } finally {
        synthesizeBtn.disabled = false;
    }
}

synthesizeBtn.addEventListener("click", synthesize);

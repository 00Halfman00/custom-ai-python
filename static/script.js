document.addEventListener("DOMContentLoaded", () => {
  const sessionId =
    Math.random().toString(36).substring(2, 15) +
    Math.random().toString(36).substring(2, 15);
  const textInput = document.getElementById("text-input");
  const status = document.getElementById("status");
  const charClosed = document.getElementById("char-closed");
  const charOpen = document.getElementById("char-open");
  const sendButton = document.getElementById("send-button");
  const voiceSelect = document.getElementById("voice-select");

  let voiceList = [];
  let lipSyncInterval;

  function populateVoiceList() {
    const allVoices = window.speechSynthesis.getVoices();
    // Prioritize Google voices, then English voices, then anything available
    let filteredVoices = allVoices.filter(
      (voice) =>
        voice.name.includes("Google") || voice.name.includes("Natural"),
    );

    if (filteredVoices.length === 0) {
      filteredVoices = allVoices.filter((voice) => voice.lang.startsWith("en"));
    }

    if (filteredVoices.length === 0) {
      filteredVoices = allVoices;
    }

    voiceList = filteredVoices;
    voiceSelect.innerHTML = "";

    let usVoiceIndex = -1;

    voiceList.forEach((voice, index) => {
      const option = document.createElement("option");
      option.value = index;
      option.textContent = `${voice.name} (${voice.lang})`;
      option.setAttribute("data-name", voice.name);
      option.setAttribute("data-lang", voice.lang);
      voiceSelect.appendChild(option);

      if (
        (voice.lang === "en-US" || voice.lang === "en_US") &&
        usVoiceIndex === -1
      ) {
        usVoiceIndex = index;
      }
    });

    if (usVoiceIndex !== -1) {
      voiceSelect.selectedIndex = usVoiceIndex;
    }
  }

  populateVoiceList();
  if (window.speechSynthesis.onvoiceschanged !== undefined) {
    window.speechSynthesis.onvoiceschanged = populateVoiceList;
  }

  const typewriter = (text, element, speed = 50) => {
    //Use Intl.Segementer to handle grapheme clusters correctly
    if (window.Intl && Intl.Segmenter) {
      const segmenter = new Intl.Segmenter(undefined, {
        granularity: "grapheme",
      });
      const segments = Array.from(segmenter.segment(text), (s) => s.segment);

      let index = 0;
      element.innerHTML = "";

      function type() {
        if (index < segments.length) {
          element.innerHTML += segments[index];
          index++;
          setTimeout(type, speed);
        }
      }
      type();
    } else {
      // Fallback for older browsers - may not handle emojis correctly
      let index = 0;
      element.innerHTML = "";

      function type() {
        if (index < text.length) {
          element.innerHTML += text.charAt(index);
          index++;
          setTimeout(type, speed);
        }
      }
      type();
    }
  };

  const speakText = (text) => {
    if (!text) return;

    try {
      if (window.speechSynthesis.speaking) {
        window.speechSynthesis.cancel();
      }

      if (lipSyncInterval) {
        clearInterval(lipSyncInterval);
        lipSyncInterval = null;
      }

      const utterance = new SpeechSynthesisUtterance(text);

      if (
        voiceSelect &&
        voiceSelect.selectedOptions &&
        voiceSelect.selectedOptions.length > 0
      ) {
        const selectedOption =
          voiceSelect.selectedOptions[0].getAttribute("data-name");
        const selectedVoice = voiceList.find(
          (voice) => voice.name === selectedOption,
        );
        if (selectedVoice) {
          utterance.voice = selectedVoice;
        }
      }

      utterance.onstart = () => {
        if (lipSyncInterval) clearInterval(lipSyncInterval);

        // Immediate first toggle
        charClosed.classList.remove("active");
        charOpen.classList.add("active");
        let mouthIsOpen = true;

        lipSyncInterval = setInterval(() => {
          if (mouthIsOpen) {
            charOpen.classList.remove("active");
            charClosed.classList.add("active");
          } else {
            charClosed.classList.remove("active");
            charOpen.classList.add("active");
          }
          mouthIsOpen = !mouthIsOpen;
        }, 170);
      };

      const stopMouth = () => {
        if (lipSyncInterval) {
          clearInterval(lipSyncInterval);
          lipSyncInterval = null;
        }
        charOpen.classList.remove("active");
        charClosed.classList.add("active");
      };

      utterance.onend = stopMouth;
      utterance.onerror = (err) => {
        console.error("SpeechSynthesisUtterance error:", err);
        stopMouth();
      };

      window.speechSynthesis.speak(utterance);
    } catch (err) {
      console.error("Error in speakText:", err);
    }
  };

  const handleSubmit = async () => {
    const text = textInput.value.trim();
    if (!text) return;

    textInput.value = "";
    textInput.style.height = "50px";
    status.textContent = "Processing...";

    try {
      const response = await fetch("/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ text: text, sessionId: sessionId }),
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(
          errorData.response || `Server error: ${response.statusText}`,
        );
      }

      const data = await response.json();
      const reply = data.response;

      if (!reply) {
        status.textContent =
          "*Bleep!* I received an empty response from my brain-mainframe.";
        return;
      }

      typewriter(reply, status);
      speakText(reply);
    } catch (error) {
      console.error("DEBUG - Detailed Error:", error);
      const errorMessage = `Error: ${error.message || "Unknown error"}`;
      status.textContent = errorMessage;
    }
  };

  sendButton.addEventListener("click", handleSubmit);

  textInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      handleSubmit();
    }
  });

  textInput.addEventListener("input", () => {
    textInput.style.height = "auto";
    textInput.style.height = `${textInput.scrollHeight}px`;
  });
});

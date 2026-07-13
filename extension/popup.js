document.addEventListener("DOMContentLoaded", function () {

    const urlText = document.getElementById("url");
    const result = document.getElementById("result");
    const button = document.getElementById("scanBtn");

    let currentURL = "";

    chrome.tabs.query(
        {
            active: true,
            currentWindow: true
        },
        function (tabs) {

            if (!tabs || tabs.length === 0) {
                urlText.innerText = "No Active Tab";
                return;
            }

            currentURL = tabs[0].url;
            urlText.innerText = currentURL;

        }
    );

    button.addEventListener("click", async function () {

        result.innerHTML = "Scanning...";

        try {

            const response = await fetch("http://127.0.0.1:5000/api/predict", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    url: currentURL
                })

            });

            const data = await response.json();

            result.innerHTML = `
                <h3>${data.prediction}</h3>
                <p>Confidence: ${data.confidence}%</p>
            `;

        } catch (error) {

            console.error(error);

            result.innerHTML = `
                <p style="color:red;">Cannot connect to Flask Server</p>
            `;

        }

    });

});
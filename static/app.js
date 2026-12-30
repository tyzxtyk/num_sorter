document.querySelector("form").addEventListener("submit", async (e) => {
    e.preventDefault();

    const numbers = document.querySelector('[name=numbers]').value;
    const algo = document.querySelector('[name=algo]').value;

    const res = await fetch("/api/sort", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({numbers, algo}),
    });
    const data = await res.json();

    const resultEl = document.querySelector("#result");
    const errorEl = document.querySelector("#error");

    if (data.error) {
        errorEl.textContent = data.error;
        resultEl.textContent = "";
    } else {
        errorEl.textContent = "";
        resultEl.textContent = data.result.join(" ");
    }
});
const input = document.getElementById("password");
const table = document.getElementById("mealyTable");

let bitCount = 0;
let lastLength = 0;

input.addEventListener("input", () => {
    const value = input.value;

    if (value.length < lastLength) {
        table.innerHTML = "";
        bitCount = 0;
        lastLength = value.length;
        return;
    }

    const bit = value[value.length - 1];
    lastLength = value.length;
    if (bit !== "0" && bit !== "1") return;

    fetch("/live", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({bit})
    })
    .then(res => res.json())
    .then(data => {
        if (data.locked) return;

        bitCount++;
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>Bit ${bitCount}</td>
            <td>${bit}</td>
            <td>${data.messages.join(", ")}</td>
        `;
        table.appendChild(row);
    });
});

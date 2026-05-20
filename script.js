function sendMessage() {

    let inputField = document.getElementById("userInput");
    let message = inputField.value;

    if(message.trim() === "") return;

    let chatbox = document.getElementById("chatbox");

    chatbox.innerHTML += `<div class="user">${message}</div>`;

    fetch("/get", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: "msg=" + message
    })
    .then(response => response.json())
    .then(data => {

        chatbox.innerHTML += `<div class="bot">${data.response}</div>`;

        chatbox.scrollTop = chatbox.scrollHeight;
    });

    inputField.value = "";
}
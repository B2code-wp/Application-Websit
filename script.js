Javascript

document.getElementById("applicationForm").addEventListener("submit", async (event) => {
    event.preventDefault();
    
    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;
    const details = document.getElementById("applicationDetails").value;

    const response = await fetch("/sendApplication", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ name, email, details })
    });

    if (response.ok) {
        alert("Application sent successfully!");
    } else {
        alert("There was an error. Please try again.");
    }
});
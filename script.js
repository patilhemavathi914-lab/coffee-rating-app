

const coffeeList = document.getElementById("coffee-list");

async function loadCoffees() {
    const response = await fetch("/items");
    const coffees = await response.json();

    coffeeList.innerHTML = "";

    coffees.forEach((coffee, index) => {
        const div = document.createElement("div");

        div.className = "coffee-item";

        if (index === 0 && coffee.votes > 0) {
            div.classList.add("leader");
        }

        const info = document.createElement("div");
        info.className = "coffee-info";

        const heading = document.createElement("h3");
        heading.textContent =
            (index === 0 && coffee.votes > 0 ? "🏆 " : "☕ ") + coffee.name;

        const count = document.createElement("span");
        count.className = "vote-count";
        count.textContent = "Votes: " + coffee.votes;

        info.appendChild(heading);
        info.appendChild(count);

        const button = document.createElement("button");
        button.textContent = "Vote";
        button.dataset.id = coffee.id;

        div.appendChild(info);
        div.appendChild(button);

        coffeeList.appendChild(div);
    });
}

// Handle only the clicked coffee
coffeeList.addEventListener("click", async function(event) {
    const button = event.target.closest("button");

    if (!button || !coffeeList.contains(button)) return;

    const id = button.dataset.id;

    button.disabled = true;

    try {
        const response = await fetch(`/items/${id}/vote`, {
            method: "POST"
        });

        if (!response.ok) {
            alert("Coffee not found!");
            return;
        }

        await loadCoffees();

    } catch (error) {
        alert("Something went wrong!");
    } finally {
        button.disabled = false;
    }
});

loadCoffees();

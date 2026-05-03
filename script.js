// Mark house as ready
function markReady() {
    const houseId = document.getElementById("houseSelect").value;
    const btn = document.querySelector("button");
    const msg = document.getElementById("statusMessage");

    btn.disabled = true;
    msg.textContent = "Submitting...";
    msg.style.color = "black";

    fetch(`/mark_ready/${houseId}`, { method: "POST" })
        .then(res => res.json())
        .then(data => {
            msg.innerHTML = "<strong>Waste marked as Ready!</strong>";
            msg.style.color = "black";
            btn.disabled = false;
        })
        .catch(() => {
            msg.innerHTML = "<strong>ERROR OCCURED !!!</strong>";
            msg.style.color = "red";
            btn.disabled = false;
        });
}

// Populate house list for consumer page
if (window.location.pathname === "/consumer") {
    fetch("/get_houses")
        .then(res => res.json())
        .then(houses => {
            const select = document.getElementById("houseSelect");
            houses.forEach(house => {
                const option = document.createElement("option");
                option.value = house.house_id || house.id;
                option.textContent = house.house_name || `House ${house.house_id}`;
                select.appendChild(option);
            });
        });
}

// Generate route and show Google Maps link
function runRoute() {
    const output = document.getElementById("routeOutput");
    const btn = document.getElementById("openMapsBtn");

    output.innerHTML = "Loading route...";
    btn.style.display = "none";

    fetch("/run_route")
        .then(res => res.json())
        .then(data => {
            if (data.error) {
                output.innerHTML = `<p style='color:red;'>${data.error}</p>`;
                return;
            }

            output.innerHTML = "<pre>Route: " + data.route + "</pre>";

            // Enable and link Google Maps button
            btn.style.display = "inline-block";
            btn.onclick = function () {
                window.open(data.maps_url, "_blank");
            };
        })
        .catch(() => {
            output.innerHTML = "<p style='color:red;'>Failed to load route.</p>";
        });
}

function resetAll() {
    if (!confirm("Are you sure you want to reset all houses to not ready?")) return;

    fetch("/reset_houses", { method: "POST" })
        .then(res => res.json())
        .then(data => {
            alert(data.status);
        })
        .catch(() => {
            alert("Error resetting houses.");
        });
}

function runRoute() {
    const output = document.getElementById("routeOutput");
    const btn = document.getElementById("openMapsBtn");

    output.innerHTML = "Loading route...";
    btn.style.display = "none";

    fetch("/run_route")
        .then(res => res.json())
        .then(data => {
            if (data.error) {
                output.innerHTML = `<p style='color:red;'>${data.error}</p>`;
                return;
            }

            output.innerHTML = "<pre>Route: " + data.route + "</pre>";
            btn.style.display = "inline-block";
            btn.onclick = function () {
                window.open(data.maps_url, "_blank");
            };
        })
        .catch(() => {
            output.innerHTML = "<p style='color:red;'>Failed to load route.</p>";
        });
}

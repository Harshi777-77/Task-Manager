const taskList = document.getElementById("task-list");
const addBtn = document.getElementById("add-btn");

function fetchTasks() {
    fetch("/api/tasks")
        .then(res => res.json())
        .then(tasks => {
            taskList.innerHTML = "";
            tasks.forEach(task => {
                const div = document.createElement("div");
                div.className = "task-card " + (task[2] == "High" ? "priority-high" : task[2] == "Medium" ? "priority-medium" : "priority-low");
                div.innerHTML = `
                <span>${task[1]} (${task[2]})</span>
                <div>
                    ${task[3] == 0 ? `<button onclick="completeTask(${task[0]})">✅</button>` : ""}
                    <button onclick="deleteTask(${task[0]})">🗑️</button>
                </div>
            `;
                taskList.appendChild(div);
            });
        });
}

addBtn.onclick = () => {
    const name = document.getElementById("task-name").value;
    const priority = document.getElementById("task-priority").value;
    if (!name) return alert("Enter task name");
    fetch("/api/tasks", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, priority })
    }).then(() => {
        document.getElementById("task-name").value = "";
        fetchTasks();
    });
}

function completeTask(id) {
    fetch(`/api/tasks/${id}/complete`, { method: "POST" })
        .then(() => fetchTasks());
}

function deleteTask(id) {
    fetch(`/api/tasks/${id}/delete`, { method: "DELETE" })
        .then(() => fetchTasks());
}

// Initial load
fetchTasks();


// Get HTML elements
const taskInput = document.querySelector("#taskInput");
const addBtn = document.querySelector("#addBtn");
const taskList = document.querySelector("#taskList");

// Store tasks in an array
let tasks = JSON.parse(localStorage.getItem("tasks")) || [];

// Save tasks in localStorage
function saveTasks() {
    localStorage.setItem("tasks", JSON.stringify(tasks));
}

// Display tasks on the webpage
function render() {

    // Clear the existing list
    taskList.innerHTML = "";

    // Display every task
    tasks.forEach(function(task, index) {

        const li = document.createElement("li");

        const span = document.createElement("span");
        span.textContent = task.text;
        span.classList.add("task-text");

        // Check if task is completed
        if (task.done) {
            span.classList.add("done");
        }

        // Mark task as complete or incomplete
        span.addEventListener("click", function() {

            tasks[index].done = !tasks[index].done;

            saveTasks();
            render();
        });

        // Create delete button
        const deleteBtn = document.createElement("button");
        deleteBtn.textContent = "Delete";
        deleteBtn.classList.add("deleteBtn");

        // Remove task
        deleteBtn.addEventListener("click", function() {

            tasks.splice(index, 1);

            saveTasks();
            render();
        });

        li.appendChild(span);
        li.appendChild(deleteBtn);

        taskList.appendChild(li);
    });
}

// Add new task
function addTask() {

    const taskText = taskInput.value.trim();

    if (taskText === "") {
        alert("Please enter a task!");
        return;
    }

    tasks.push({
        text: taskText,
        done: false
    });

    taskInput.value = "";

    saveTasks();
    render();
}

// Add button click event
addBtn.addEventListener("click", addTask);

// Allow Enter key to add task
taskInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        addTask();
    }
});

// Display saved tasks when page loads
render();

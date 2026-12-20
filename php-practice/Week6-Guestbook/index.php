
<?php
// Connect to SQLite database
$pdo = new PDO("sqlite:" . __DIR__ . "/data.sqlite");

// Show database errors
$pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

// Create messages table if it does not exist
$pdo->exec("
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        body TEXT NOT NULL
    )
");

// Variables
$name = "";
$message = "";
$errors = [];
$success = "";

// Check if form was submitted
if ($_SERVER["REQUEST_METHOD"] === "POST") {

    // Receive and clean user input
    $name = trim($_POST["name"] ?? "");
    $message = trim($_POST["message"] ?? "");

    // Validate name
    if ($name === "") {
        $errors["name"] = "Please enter your name.";
    }

    // Validate message
    if ($message === "") {
        $errors["message"] = "Please enter your message.";
    }

    // Save data if there are no errors
    if (empty($errors)) {

        // Prepare SQL statement
        $stmt = $pdo->prepare(
            "INSERT INTO messages (name, body) VALUES (?, ?)"
        );

        // Execute statement with user data
        $stmt->execute([$name, $message]);

        $success = "Your message has been saved!";

        // Clear form fields
        $name = "";
        $message = "";
    }
}

// Get latest messages from database
$messages = $pdo->query(
    "SELECT * FROM messages ORDER BY id DESC"
)->fetchAll(PDO::FETCH_ASSOC);

?>

<!DOCTYPE html>
<html>
<head>
    <title>My Guestbook</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            padding: 30px;
        }

        .container {
            max-width: 600px;
            margin: auto;
            background: white;
            padding: 25px;
            border-radius: 10px;
        }

        input, textarea {
            width: 100%;
            padding: 10px;
            margin-top: 8px;
            box-sizing: border-box;
        }

        button {
            background-color: #333;
            color: white;
            padding: 10px 20px;
            border: none;
            cursor: pointer;
        }

        .error {
            color: red;
            font-size: 14px;
        }

        .success {
            color: green;
        }

        .message-box {
            background: #f4f4f4;
            padding: 12px;
            margin-top: 12px;
            border-radius: 5px;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>My Guestbook</h1>

    <p>Leave your name and message below.</p>

    <!-- Guestbook form -->
    <form method="post">

        <label>Name:</label>

        <input
            type="text"
            name="name"
            value="<?= htmlspecialchars($name, ENT_QUOTES, 'UTF-8') ?>"
        >

        <?php if (isset($errors["name"])): ?>
            <p class="error">
                <?= htmlspecialchars($errors["name"], ENT_QUOTES, 'UTF-8') ?>
            </p>
        <?php endif; ?>

        <br>

        <label>Message:</label>

        <textarea name="message" rows="4"><?= htmlspecialchars($message, ENT_QUOTES, 'UTF-8') ?></textarea>

        <?php if (isset($errors["message"])): ?>
            <p class="error">
                <?= htmlspecialchars($errors["message"], ENT_QUOTES, 'UTF-8') ?>
            </p>
        <?php endif; ?>

        <br><br>

        <button type="submit">Submit Message</button>

    </form>

    <!-- Success message -->
    <?php if ($success !== ""): ?>
        <p class="success">
            <?= htmlspecialchars($success, ENT_QUOTES, 'UTF-8') ?>
        </p>
    <?php endif; ?>

    <hr>

    <!-- Display saved messages -->
    <h2>Visitor Messages</h2>

    <?php if (empty($messages)): ?>

        <p>No messages yet.</p>

    <?php else: ?>

        <?php foreach ($messages as $row): ?>

            <div class="message-box">

                <strong>
                    <?= htmlspecialchars($row["name"], ENT_QUOTES, 'UTF-8') ?>
                </strong>

                <p>
                    <?= nl2br(htmlspecialchars($row["body"], ENT_QUOTES, 'UTF-8')) ?>
                </p>

            </div>

        <?php endforeach; ?>

    <?php endif; ?>

</div>

</body>
</html>

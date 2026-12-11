
<?php
$title = "Student Grade Calculator";
include "header.php";

// Student names and their scores
$students = [
    ["name" => "Ali", "score" => 95],
    ["name" => "Sara", "score" => 82],
    ["name" => "Ahmed", "score" => 74],
    ["name" => "Ayesha", "score" => 63],
    ["name" => "Usman", "score" => 45]
];

// Function to calculate grade
function calculateGrade($score) {
    if ($score >= 80) {
        return "A";
    } elseif ($score >= 60) {
        return "B";
    } else {
        return "C";
    }
}

// Calculate total marks
$total = 0;

foreach ($students as $student) {
    $total += $student["score"];
}

// Calculate class average
$average = $total / count($students);
?>

<h2>Student Grade Calculator</h2>

<table border="1" cellpadding="10">
    <tr>
        <th>Student Name</th>
        <th>Score</th>
        <th>Grade</th>
    </tr>

    <?php foreach ($students as $student): ?>
        <tr>
            <td><?= $student["name"] ?></td>
            <td><?= $student["score"] ?></td>
            <td><?= calculateGrade($student["score"]) ?></td>
        </tr>
    <?php endforeach; ?>
</table>

<h3>Class Average: <?= number_format($average, 2) ?></h3>

<?php include "footer.php"; ?>

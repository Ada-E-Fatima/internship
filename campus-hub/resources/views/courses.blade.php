
<x-layout>

    <h2>Our Courses</h2>

    <ul>
        @forelse ($courses as $course)
            <li>{{ $course }}</li>
        @empty
            <li>No courses yet.</li>
        @endforelse
    </ul>

</x-layout>

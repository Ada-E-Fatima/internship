<x-layout title="Home">

  <section class="hero">
    <div class="container">
      <span class="badge">New semester, new skills</span>
      <h2>Welcome to {{ $clubName }}</h2>
      <p>Learn Python, web development and Laravel by building real projects with friends.</p>
      <div class="hero-buttons">
        <a href="{{ route('contact') }}" class="btn">Join the club</a>
        <a href="{{ route('about') }}" class="btn btn-ghost">Learn more</a>
      </div>
    </div>
  </section>

  <section class="block">
    <div class="container">
      <h3 class="section-title">What we offer</h3>
      <div class="grid">
        <article class="card"><div class="icon">&#128187;</div><h4>Weekly workshops</h4><p>Hands-on sessions on Python, HTML, CSS and Laravel.</p></article>
        <article class="card"><div class="icon">&#128101;</div><h4>Project teams</h4><p>Work with other students and build something real.</p></article>
        <article class="card"><div class="icon">&#127891;</div><h4>Beginner friendly</h4><p>No experience needed. We help you from day one.</p></article>
      </div>
    </div>
  </section>

  <section class="cta">
    <div class="container">
      <h3>Ready to start coding?</h3>
      <p>Everyone is welcome.</p>
      <a href="{{ route('contact') }}" class="btn btn-white">Contact us</a>
    </div>
  </section>

</x-layout>
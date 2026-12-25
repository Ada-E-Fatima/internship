<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{{ $title ?? 'Campus Coding Club' }}</title>
  <link rel="stylesheet" href="{{ asset('css/style.css') }}">
</head>
<body>
  <header class="site-header">
    <div class="container header-top">
      <a href="{{ route('home') }}" class="logo">&lt;/&gt; Campus Coding Club</a>
      <nav>
        <a href="{{ route('home') }}">Home</a>
        <a href="{{ route('about') }}">About</a>
        <a href="{{ route('contact') }}" class="nav-cta">Contact</a>
      </nav>
    </div>
  </header>

  <main>{{ $slot }}</main>

  <footer class="site-footer">
    <div class="container footer-grid">
      <div><h4>Campus Coding Club</h4><p>Learn. Build. Share.</p></div>
      <div>
        <h4>Pages</h4>
        <a href="{{ route('home') }}">Home</a>
        <a href="{{ route('about') }}">About</a>
        <a href="{{ route('contact') }}">Contact</a>
      </div>
      <div><h4>Meet us</h4><p>Computer Lab<br>Every Friday</p></div>
    </div>
    <p class="copyright">&copy; 2026 Campus Coding Club</p>
  </footer>
</body>
</html>
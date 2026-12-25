<?php

namespace App\Http\Controllers;

class PageController extends Controller
{
    /** Show the home page. */
    public function home()
    {
        return view('home', ['clubName' => 'Campus Coding Club']);
    }

    /** Show the about page. */
    public function about()
    {
        return view('about');
    }

    /** Show the contact page. */
    public function contact()
    {
        return view('contact');
    }
}
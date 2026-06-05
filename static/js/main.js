/**
 * EduPortal Main JavaScript
 * This file handles global UI interactions and shared logic.
 */

$(document).ready(function() {
    console.log("EduPortal initialized.");

    // Smooth scroll for anchor links
    $('a[href^="#"]').on('click', function(event) {
        var target = $(this.getAttribute('href'));
        if( target.length ) {
            event.preventDefault();
            $('html, body').stop().animate({
                scrollTop: target.offset().top - 80
            }, 1000);
        }
    });

    // Mobile menu toggle (placeholder for future implementation)
    $('.fa-bars').closest('button').on('click', function() {
        console.log("Mobile menu clicked");
    });
});

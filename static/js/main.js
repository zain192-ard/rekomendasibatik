// Hamburger
const hamburgerBtn = document.getElementById("hamburger-btn");
const navLinks = document.getElementById("nav-links");

if (hamburgerBtn) {
  hamburgerBtn.addEventListener("click", () => {
    navLinks.classList.toggle("active");
  });
}

// Slideshow
let currentSlideIndex = 0;
const slides = document.querySelectorAll(".slide");
const dots = document.querySelectorAll(".slide-dot");

function showSlide(index) {
  slides.forEach(slide => slide.classList.remove("active"));
  dots.forEach(dot => dot.classList.remove("active"));

  slides[index].classList.add("active");
  dots[index].classList.add("active");

  currentSlideIndex = index;
}

function currentSlide(index) {
  showSlide(index);
}

function nextSlide() {
  currentSlideIndex = (currentSlideIndex + 1) % slides.length;
  showSlide(currentSlideIndex);
}

if (slides.length > 0) {
  setInterval(nextSlide, 3000);
}

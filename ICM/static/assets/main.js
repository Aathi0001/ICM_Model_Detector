const showMenu = (toggleId, navId) => {
    const toggle = document.getElementById(toggleId),
    nav = document.getElementById(navId)

    if(toggle && nav){
        toggle.addEventListener('click', () =>{
        nav.classList.toggle('show')
        });
    }
}

showMenu('toggle','menu')
   
   
const navLink = document.querySelectorAll('.link')
navLink.forEach(n => n.classList.remove('active'))
    
function linkAction(){
    navLink.forEach(n => n.classList.remove('active'))
    this.classList.add('active')
    const navMenu = document.getElementById('menu')
    navMenu.classList.remove('show')
    }
navLink.forEach(n => n.addEventListener('click', linkAction))

 // Get all elements with the "place-link" class
 const placeLinks = document.querySelectorAll(".place-link");

 // Attach a click event handler to each place link
 placeLinks.forEach(link => {
     link.addEventListener("click", function(event) {
         event.preventDefault();
         
         // Get the image source from the data-image-src attribute
         const imageSrc = link.getAttribute("data-image-src");

         // Open a new window or modal to display the image
         const newWindow = window.open(imageSrc, "_blank");
         
         // If you want to open the image in a new browser tab, you can use:
         // window.location.href = imageSrc;
     });
 });

 
const slides = document.querySelectorAll('.carousel-slide');

let currentSlide = 0;

function nextSlide() {
  slides[currentSlide].style.display = 'none';
  currentSlide = (currentSlide + 1) % slides.length;
  slides[currentSlide].style.display = 'block';
}

// Change slide every 3 seconds
setInterval(nextSlide, 3000);

function uploadImages() {
    var fileInput = document.getElementById('fileInput');
    var files = fileInput.files;
    if (files.length === 0) {
        alert("Please select one or more files.");
        return;
    }

    var formData = new FormData();
    for (var i = 0; i < files.length; i++) {
        formData.append('files', files[i]);
    }

    fetch('/upload', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        displayResults(data);
    })
    .catch(error => {
        console.error('Error:', error);
    });
}

function displayResults(results) {
    var resultsDiv = document.getElementById('prediction-results');
    resultsDiv.innerHTML = '';
    for (var filename in results) {
        var fileResults = results[filename];
        var fileHeader = document.createElement('h2');
        fileHeader.textContent = filename;
        resultsDiv.appendChild(fileHeader);
        for (var model in fileResults) {
            var resultText = '<strong>' + model + ':</strong> ' + fileResults[model];
            var resultElement = document.createElement('p');
            resultElement.innerHTML = resultText;
            resultsDiv.appendChild(resultElement);
        }
    }
}

// Display selected file names
var fileInput = document.getElementById('fileInput');
var fileNameContainer = document.getElementById('fileNameContainer');
fileInput.addEventListener('change', function() {
    if (fileInput.files.length > 0) {
        var fileNames = Array.from(fileInput.files).map(file => file.name).join(', ');
        fileNameContainer.textContent = fileNames;
    } else {
        fileNameContainer.textContent = 'No files chosen';
    }
});
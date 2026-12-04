let menuBtn = document.getElementById("menuBtn");
let closeBtn = document.getElementById("closeBtn");
let menu = document.getElementById("menu");


menuBtn.addEventListener("click", () => {
    menu.classList.toggle("show");
});

closeBtn.addEventListener("click", () => {
    menu.classList.remove("show");
});



let cartBtn = document.getElementById("shop-cart");
let clear_cart = document.getElementById("clear-cart");
let loader = document.getElementById("loader");

function spinner(){
    loader.style.display = "flex";
    setTimeout(function() {
        window.location.href = "/cart";
    }, 2000);
}


cartBtn.addEventListener("click", function() {
    spinner();
});

function added(){
    alert("Coffee added to Cart");
};

clear_cart.addEventListener('click', function(){
    spinner();
})

function load(){
    loader.style.display = "flex";
    setTimeout(function(){
        window.location.href = '/home';
    }, 3000);
};
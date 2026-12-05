from flask import Flask, render_template,request, redirect


app = Flask(__name__)

products = {
    "cappuccino" :{
        "image" : "images/cappacuino.png",
        "price" : 180
    },

    "Espresso" :{
        "image" : "images/espresso.png",
        "price" : 120
    },

    "Latte" :{
        "image" : "images/latte.png",
        "price" : 150
    },

    "Americano" :{
        "image" : "images/americano.png",
        "price" : 160
    },

    "Mocha" :{
        "image" : "images/mocha.png",
        "price" : 180
    },

    "Cold Brew" :{
        "image" : "images/coldbrew.png",
        "price" : 130
    },

    "Caramel Macchiato" :{
        "image" : "images/Caramel Macchiato.png",
        "price" : 200
    },

    "Flat White" :{
        "image" : "images/Flat White.png",
        "price" : 130
    },

    "Frappuccino" :{
        "image" : "images/Frappuccino.png",
        "price" : 220
    },

    "Veitnamese Coffee" :{
        "image" : "images/vitnam.png",
        "price" : 250
    }
}

cart = []

@app.route('/')
def index():
    return redirect('/home')

@app.route('/home', methods = ['GET', 'POST'])
def home():
    if request.method == 'POST':
        coffee = request.form['coffee']
        cart.append({
            "name" : coffee,
            "image": products[coffee]['image'],
            "price": products[coffee]['price'],
            "quantity": 1
        })
    return render_template('index.html')


@app.route('/cart')
def cart_page():
    grand_total = 0

    for item in cart:
        grand_total += item['price'] * item['quantity']

    return render_template('cart.html', items = cart, grand_total = grand_total)    


@app.route('/info')
def info():
    return render_template('info.html')


@app.route('/clear_cart', methods = ['GET', 'POST'])
def clear_cart():
    if request.method == 'POST':
        cart.clear()
    return redirect('/cart')


@app.route('/remove_item/<coffee>')
def remove_item(coffee):
    for item in cart:
        if item['name'] == coffee:
            cart.remove(item)
            break
    return redirect('/cart')


if __name__ == "__main__":
    app.run(debug=True, port=8000)
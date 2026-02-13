from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)

# -------- Taxi Class --------
class Taxi:
    def __init__(self, id):
        self.id = id
        self.current_point = 'A'
        self.free_time = 0
        self.total_earnings = 0
        self.trips = []

# -------- Booking Class --------
class Booking:
    def __init__(self, booking_id, customer_id, pickup, drop, pickup_time, drop_time, amount):
        self.booking_id = booking_id
        self.customer_id = customer_id
        self.pickup = pickup
        self.drop = drop
        self.pickup_time = pickup_time
        self.drop_time = drop_time
        self.amount = amount

# Create 4 taxis
taxis = [Taxi(i+1) for i in range(4)]
booking_id = 1

# -------- Home Page --------
@app.route('/')
def home():
    return render_template("index.html")

# -------- Book Taxi --------
@app.route('/book', methods=['POST'])
def book_taxi():
    global booking_id

    customer_id = int(request.form['customer_id'])
    pickup = request.form['pickup']
    drop = request.form['drop']
    pickup_time = int(request.form['time'])

    available_taxis = []

    if pickup==drop:
        return render_template("result.html",message="Pickup and Drop cannot be same!")

    # find free taxis
    for taxi in taxis:
        distance_to_customer = abs(ord(taxi.current_point) - ord(pickup))
        reach_time = taxi.free_time + distance_to_customer

        if reach_time <= pickup_time:
            available_taxis.append((distance_to_customer, taxi.total_earnings, taxi))

    # if no taxi
    if len(available_taxis) == 0:
        return render_template("result.html", message="No Taxi Available at this time. Please try later.")

    # sort properly
    available_taxis.sort(key=lambda x: (x[0], x[1]))
    chosen_taxi = available_taxis[0][2]

    # trip calculation
    distance = abs(ord(drop) - ord(pickup)) * 15
    travel_time = abs(ord(drop) - ord(pickup))
    drop_time = pickup_time + travel_time

    if distance <= 5:
        fare = 100
    else:
        fare = 100 + (distance - 5) * 10

    # update taxi
    chosen_taxi.current_point = drop
    chosen_taxi.free_time = drop_time
    chosen_taxi.total_earnings += fare

    trip = Booking(booking_id, customer_id, pickup, drop, pickup_time, drop_time, fare)
    chosen_taxi.trips.append(trip)

    message = "Taxi-" + str(chosen_taxi.id) + " is allotted"


    # Trip calculation
    distance = abs(ord(drop) - ord(pickup)) * 15
    travel_time = abs(ord(drop) - ord(pickup))
    drop_time = pickup_time + travel_time

    if distance <= 5:
        fare = 100
    else:
        fare = 100 + (distance - 5) * 10


    # store result temporarily
    app.config['message'] = message
    app.config['fare'] = fare
    app.config['drop_time'] = drop_time
    app.config['pickup'] = pickup
    app.config['drop'] = drop
    app.config['pickup_time'] = pickup_time
    app.config['booking_id'] = booking_id

    booking_id += 1
    return redirect(url_for('result'))

    


# -------- Taxi Details --------
@app.route('/result')
def result():
    return render_template("result.html")


@app.route('/details')
def details():
    return render_template("details.html", taxis=taxis)

@app.route('/fare', methods=['POST'])
def check_fare():
    pickup = request.form['pickup']
    drop = request.form['drop']

    distance = abs(ord(drop) - ord(pickup)) * 15

    if distance <= 5:
        fare = 100
    else:
        fare = 100 + (distance - 5) * 10

    return render_template("fare.html", pickup=pickup, drop=drop, distance=distance, fare=fare)


if __name__ == "__main__":
    app.run(debug=True,use_reloader=False)

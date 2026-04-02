distance_mi=3
is_raining= False
has_bike= True
has_car= False
has_ride_share_app= False

if not distance_mi:
    print(False)
    print("No distance to travel. STAYING PUT!")

elif distance_mi <=1:
    if not is_raining:
        print(True)
        print("Nice it's a short walk and the weather is clear")
    else:
        print(False)
        print("Too rainy for a short walk")

elif distance_mi <=6:
    if has_bike and not is_raining:
        print(True)
        print("Perfect biking weather")
    else:
        print(False)
        print("Can't bike-either no bike or bad weather")

else:
    if has_car or has_ride_share_app:
        print(True)
        print("Long trip covered! Hop in and go")
    else:
        print(False)
        print("Too far with no transport options")
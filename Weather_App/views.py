from django.shortcuts import render, HttpResponse
import requests
import datetime

# Create your views here.
def home(request):

    if 'city' in request.POST:
        city = request.POST["city"]
    else:
        city = "jaipur"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=fbbf993ffd1a964d5a11ed6e3ed0912c"
    PARAMS = {'units':'metric'}

    data = requests.get(url,PARAMS).json()
    description = data['weather'][0]['description']
    icon = data['weather'][0]['icon']
    temp = data['main']['temp']

    day = datetime.date.today()


    # Get city-specific background image for ANY city in the world
    def get_city_image(city_name):
        try:
            # Using Pixabay API (free, no API key needed for basic usage)
            pixabay_url = f"https://pixabay.com/api/?key=9656065-a4094594c34f515e1b84e8ae6&q={city_name}+city+skyline&image_type=photo&category=places&min_width=1920&min_height=1080&per_page=3"
            
            response = requests.get(pixabay_url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data['hits']:
                    # Get the first high-quality image
                    return data['hits'][0]['largeImageURL']
            
            # If Pixabay fails, try Unsplash as backup
            unsplash_url = f"https://source.unsplash.com/1920x1080/{city_name.replace(' ', '%20')}"
            return unsplash_url
            
        except Exception as e:
            print(f"Error fetching image for {city_name}: {e}")
            # Fallback to a beautiful default image
            return "https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1920&h=1080"
    
    image_url = get_city_image(city)
    
    return render(request, "Weather_Temp/index.html",{
        'description':description, 
        'icon':icon, 
        'temp':temp, 
        'day':day, 
        'city':city,
        'image_url': image_url
    })
# Weather App 🌤️

A beautiful Django weather application that displays current weather information with dynamic city-specific background images.

## Features

- 🌍 **Global Weather Data**: Get weather information for any city worldwide
- 🖼️ **Dynamic Backgrounds**: Beautiful city-specific background images that change based on the searched city
- 📱 **Responsive Design**: Works perfectly on desktop and mobile devices
- 🎨 **Modern UI**: Clean, glassmorphism design with smooth animations
- ⚡ **Fast & Reliable**: Uses OpenWeatherMap API for accurate weather data

## Screenshots

![Weather App Screenshot](screenshot.png)

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/weather-app.git
   cd weather-app
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django requests
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Open your browser**
   Navigate to `http://127.0.0.1:8000/`

## API Configuration

The app uses OpenWeatherMap API. The API key is included for demo purposes, but for production use, you should:

1. Get your own API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Replace the API key in `Weather_App/views.py`

## Technologies Used

- **Backend**: Django (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **APIs**: 
  - OpenWeatherMap API (Weather data)
  - Unsplash API (City background images)
- **Styling**: CSS Grid, Flexbox, Glassmorphism effects

## Project Structure

```
Weather_Main/
├── Weather_App/
│   ├── static/
│   │   └── style.css
│   ├── templates/
│   │   └── Weather_Temp/
│   │       └── index.html
│   ├── views.py
│   ├── urls.py
│   └── models.py
├── Weather_Main/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
└── README.md
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Weather data provided by [OpenWeatherMap](https://openweathermap.org/)
- Background images from [Unsplash](https://unsplash.com/)
- Icons from [OpenWeatherMap Icons](https://openweathermap.org/weather-conditions)
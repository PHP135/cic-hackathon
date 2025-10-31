document.addEventListener("DOMContentLoaded", () => {
    const weatherBox = document.getElementById("weather-info");

    const weatherData = {
        location: "Ontario Farm",
        temperature: "18°C",
        condition: "☀️ Sunny",
        humidity: "60%",
        wind: "Northeast wind 10 km/h"
    };

    weatherBox.innerHTML = `
        <h3>${weatherData.location}</h3>
        <p>Temperture: ${weatherData.temperature}</p>
        <p>weather: ${weatherData.condition}</p>
        <p>Humidity: ${weatherData.humidity}</p>
        <p>Wind Speed: ${weatherData.wind}</p>
    `;
});

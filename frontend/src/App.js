import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [messages, setMessages] = useState([]);
  const [inputMessage, setInputMessage] = useState('');
  const [location, setLocation] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const [selectedLocation, setSelectedLocation] = useState(null);
  const [showMap, setShowMap] = useState(false);
  const [userLocation, setUserLocation] = useState(null);
  const [locationPermission, setLocationPermission] = useState('prompt');
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Request location permission on first load
  useEffect(() => {
    const requestLocationPermission = () => {
      if (!navigator.geolocation) {
        console.log('Geolocation is not supported by this browser.');
        return;
      }

      // Check if we already have permission
      navigator.permissions.query({ name: 'geolocation' }).then((result) => {
        if (result.state === 'granted') {
          // Already have permission, get location
          getUserLocation();
        } else if (result.state === 'prompt') {
          // Ask for permission
          getUserLocation();
        }
        // If denied, don't do anything - user will need to manually request
      });
    };

    // Request permission after a short delay to let the app load
    const timer = setTimeout(requestLocationPermission, 1000);
    return () => clearTimeout(timer);
  }, []);

  const sendMessage = async () => {
    if (!inputMessage.trim()) return;

    // If no location is set and we haven't tried to get user location yet
    if (!location.trim() && !userLocation && locationPermission !== 'denied') {
      // Try to get user location first
      await new Promise((resolve) => {
        getUserLocation();
        // Wait a bit for location to be set
        setTimeout(resolve, 2000);
      });
    }

    const userMessage = {
      type: 'user',
      content: inputMessage,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsLoading(true);
    setError(null);

    try {
      const payload = {
        message: inputMessage
      };
      
      if (location.trim()) {
        payload.location = location.trim();
      }
      
      const response = await axios.post('/api/chat', payload);

      const botMessage = {
        type: 'bot',
        content: response.data.message,
        locations: response.data.locations || [],
        timestamp: new Date()
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (err) {
      setError('Failed to send message. Please try again.');
      console.error('Error sending message:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  const getUserLocation = () => {
    if (!navigator.geolocation) {
      setError('Geolocation is not supported by this browser.');
      return;
    }

    setIsLoading(true);
    setError(null);
    setLocationPermission('prompt');

    navigator.geolocation.getCurrentPosition(
      (position) => {
        const { latitude, longitude } = position.coords;
        setUserLocation({ latitude, longitude });
        
        // Reverse geocode to get city name
        fetch(`https://maps.googleapis.com/maps/api/geocode/json?latlng=${latitude},${longitude}&key=${process.env.REACT_APP_GOOGLE_MAPS_API_KEY}`)
          .then(response => response.json())
          .then(data => {
            if (data.results && data.results.length > 0) {
              const addressComponents = data.results[0].address_components;
              const cityComponent = addressComponents.find(component => 
                component.types.includes('locality') || 
                component.types.includes('administrative_area_level_2')
              );
              
              if (cityComponent) {
                setLocation(cityComponent.long_name);
              } else {
                setLocation(`${latitude.toFixed(4)}, ${longitude.toFixed(4)}`);
              }
            }
          })
                  .catch(err => {
          setLocation(`${latitude.toFixed(4)}, ${longitude.toFixed(4)}`);
        })
        .finally(() => {
          setIsLoading(false);
          setLocationPermission('granted');
        });
      },
      (error) => {
        setIsLoading(false);
        switch (error.code) {
          case error.PERMISSION_DENIED:
            setError('Location permission denied. Please enable location access.');
            setLocationPermission('denied');
            break;
          case error.POSITION_UNAVAILABLE:
            setError('Location information unavailable.');
            setLocationPermission('denied');
            break;
          case error.TIMEOUT:
            setError('Location request timed out.');
            setLocationPermission('denied');
            break;
          default:
            setError('An unknown error occurred getting location.');
            setLocationPermission('denied');
            break;
        }
      },
      {
        enableHighAccuracy: true,
        timeout: 10000,
        maximumAge: 300000 // 5 minutes
      }
    );
  };

  const viewLocationOnMap = (location) => {
    setSelectedLocation(location);
    setShowMap(true);
  };

  const openGoogleMaps = (location) => {
    window.open(location.google_maps_url, '_blank');
  };

  const getDirections = (location) => {
    const directionsUrl = `https://www.google.com/maps/dir//${encodeURIComponent(location.address)}`;
    window.open(directionsUrl, '_blank');
  };

  const LocationCard = ({ location }) => (
    <div className="location-card">
      <h3>{location.name}</h3>
      <p>{location.address}</p>
      {location.rating && (
        <p className="rating">Rating: {location.rating} ⭐</p>
      )}
      {location.types && location.types.length > 0 && (
        <div className="types">
          {location.types.slice(0, 3).map((type, index) => (
            <span key={index} className="type-tag">{type}</span>
          ))}
        </div>
      )}
      <div className="location-actions">
        <button 
          className="view-map-btn"
          onClick={() => viewLocationOnMap(location)}
        >
          View on Map
        </button>
        <button 
          className="directions-btn"
          onClick={() => openGoogleMaps(location)}
        >
          Open in Maps
        </button>
        <button 
          className="directions-btn"
          onClick={() => getDirections(location)}
        >
          Get Directions
        </button>
      </div>
    </div>
  );

  const MapComponent = ({ location }) => {
    const mapRef = useRef(null);

    useEffect(() => {
      if (!location || !mapRef.current) return;

      const loadMap = async () => {
        try {
          const { Loader } = await import('@googlemaps/js-api-loader');
          
          const loader = new Loader({
            apiKey: process.env.REACT_APP_GOOGLE_MAPS_API_KEY || 'YOUR_API_KEY',
            version: 'weekly'
          });

          const google = await loader.load();
          
          const map = new google.maps.Map(mapRef.current, {
            center: { lat: location.latitude, lng: location.longitude },
            zoom: 15,
          });

          new google.maps.Marker({
            position: { lat: location.latitude, lng: location.longitude },
            map: map,
            title: location.name
          });
        } catch (error) {
          console.error('Error loading map:', error);
        }
      };

      loadMap();
    }, [location]);

    return (
      <div className="maps-container">
        <div ref={mapRef} style={{ width: '100%', height: '100%' }} />
      </div>
    );
  };

  return (
    <div className="App">
      <div className="container">
        <div className="chat-container">
          <div className="chat-header">
            <h1>LLM Maps</h1>
            <p>Ask me about places to go, eat, or visit!</p>
            {locationPermission === 'granted' && userLocation && (
              <div className="location-status">
                📍 Using your location
              </div>
            )}
            {locationPermission === 'denied' && (
              <div className="location-status denied">
                ⚠️ Location access denied
              </div>
            )}
          </div>
          
          <div className="chat-messages">
            {messages.map((message, index) => (
              <div key={index} className={`message ${message.type}-message`}>
                <div>{message.content}</div>
                {message.locations && message.locations.length > 0 && (
                  <div style={{ marginTop: '10px' }}>
                    <h4>Found locations:</h4>
                    {message.locations.map((location, locIndex) => (
                      <LocationCard key={locIndex} location={location} />
                    ))}
                  </div>
                )}
              </div>
            ))}
            {isLoading && (
              <div className="loading">
                <div>
                  {locationPermission === 'prompt' ? 'Getting your location...' : 'Thinking...'}
                </div>
              </div>
            )}
            {error && (
              <div className="error">{error}</div>
            )}
            <div ref={messagesEndRef} />
          </div>
          
          <div className="chat-input">
            <input
              type="text"
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask me about places to go, eat, or visit..."
              disabled={isLoading}
            />
            {/* <div className="location-input-group">
              <button 
                onClick={getUserLocation}
                disabled={isLoading}
                className="location-btn"
                title="Use my current location"
              >
                📍
              </button>
            </div> */}
            <button 
              onClick={sendMessage}
              disabled={isLoading || !inputMessage.trim()}
            >
              Send
            </button>
          </div>
        </div>

        {showMap && selectedLocation && (
          <div>
            <h2>{selectedLocation.name}</h2>
            <MapComponent location={selectedLocation} />
            <button 
              onClick={() => setShowMap(false)}
              style={{ marginTop: '10px', padding: '8px 16px' }}
            >
              Close Map
            </button>
          </div>
        )}
      </div>
    </div>
  );
}

export default App; 
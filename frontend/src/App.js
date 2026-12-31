import { useState, useEffect } from 'react';
import axios from 'axios';

const API_BASE = 'http://localhost:8000';

// Generates a unique idempotency key per order submission
const generateIdempotencyKey = () => {
  return crypto.randomUUID
    ? crypto.randomUUID()
    : `order-${Date.now()}-${Math.random().toString(36).slice(2)}`;
};

function App() {
  const [restaurants, setRestaurants] = useState([]);
  const [orders, setOrders] = useState([]);
  const [restaurantId, setRestaurantId] = useState('');
  const [userName, setUserName] = useState('');
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');

  const fetchData = async () => {
    try {
      const [resRest, resOrders] = await Promise.all([
        axios.get(`${API_BASE}/restaurants`),
        axios.get(`${API_BASE}/orders`),
      ]);
      setRestaurants(resRest.data.available_restaurants || []);
      setOrders(resOrders.data.all_orders || []);
    } catch (err) {
      setError('Failed to load data. Is FastAPI running on port 8000?');
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const handlePlaceOrder = async (e) => {
    e.preventDefault();
    setMessage('');
    setError('');

    const idempotencyKey = generateIdempotencyKey();

    try {
      await axios.post(
        `${API_BASE}/orders`,
        {
          restaurant_id: Number(restaurantId),
          user_name: userName,
          idempotency_key: idempotencyKey,
        },
        {
          headers: { 'Idempotency-Key': idempotencyKey },
        }
      );
      setMessage('Order placed successfully!');
      setUserName('');
      fetchData();
    } catch (err) {
      const detail = err.response?.data?.detail;
      setError(
        typeof detail === 'string'
          ? detail
          : JSON.stringify(detail) || 'Failed to place order.'
      );
    }
  };

  const handleCancelOrder = async (orderId) => {
    setMessage('');
    setError('');
    try {
      await axios.delete(`${API_BASE}/orders/${orderId}`);
      setMessage(`Order #${orderId} cancelled.`);
      fetchData();
    } catch (err) {
      const detail = err.response?.data?.detail;
      setError(typeof detail === 'string' ? detail : 'Failed to cancel order.');
    }
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif', maxWidth: '750px' }}>
      <h1>Food Delivery System</h1>

      {message && <p style={{ color: 'green' }}>{message}</p>}
      {error && <p style={{ color: 'red' }}>{error}</p>}

      <h2>Restaurants</h2>
      <ul>
        {restaurants.map((r) => (
          <li key={r.id}>
            <strong>#{r.id} {r.restaurant_name}</strong> — {r.is_open ? 'Open' : 'Closed'}
          </li>
        ))}
      </ul>

      <h2>Place an Order</h2>
      <form
        onSubmit={handlePlaceOrder}
        style={{ display: 'flex', gap: '8px', flexWrap: 'wrap', marginBottom: '20px' }}
      >
        <select
          value={restaurantId}
          onChange={(e) => setRestaurantId(e.target.value)}
          required
        >
          <option value="">Select Restaurant</option>
          {restaurants.map((r) => (
            <option key={r.id} value={r.id}>
              #{r.id} {r.restaurant_name} ({r.is_open ? 'Open' : 'Closed'})
            </option>
          ))}
        </select>

        <input
          type="text"
          placeholder="Your name"
          value={userName}
          onChange={(e) => setUserName(e.target.value)}
          required
        />

        <button type="submit">Place Order</button>
      </form>

      <h2>Orders</h2>
      <ul>
        {orders.map((o) => (
          <li key={o.order_id} style={{ marginBottom: '8px' }}>
            Order #{o.order_id} | {o.restaurant_name} (#{o.restaurant_id}) | User: {o.user_name} (ID: {o.user_id}) |{' '}
            <strong>{o.is_active ? 'Active' : 'Cancelled'}</strong>{' '}
            {o.is_active && (
              <button onClick={() => handleCancelOrder(o.order_id)}>Cancel</button>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
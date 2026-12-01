import axios from 'axios';

export async function postChat(payload) {
  const response = await axios.post('/api/chat', payload);
  return response.data;
}

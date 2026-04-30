import { useEffect, useState } from 'react';
import { StyleSheet, Text, View, ActivityIndicator } from 'react-native';

export default function App() {
  const [apiMessage, setApiMessage] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // ATENÇÃO: Troque pelo IP que você pegou no terminal!
    const backendUrl = 'http://192.168.15.9:8000/'; 

    fetch(backendUrl)
      .then(response => response.json())
      .then(data => {
        setApiMessage(data.status);
        setLoading(false);
      })
      .catch(error => {
        setApiMessage('Erro na conexão: ' + error.message);
        setLoading(false);
      });
  }, []);

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Rede Social de Filmes</Text>
      
      {loading ? (
        <ActivityIndicator size="large" color="#0000ff" />
      ) : (
        <View style={styles.card}>
          <Text style={styles.label}>Status do Backend:</Text>
          <Text style={styles.message}>{apiMessage}</Text>
        </View>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
    alignItems: 'center',
    justifyContent: 'center',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 30,
  },
  card: {
    backgroundColor: '#fff',
    padding: 20,
    borderRadius: 10,
    elevation: 3, // Sombra no Android
    shadowColor: '#000', // Sombra no iOS
    shadowOpacity: 0.1,
    shadowRadius: 5,
  },
  label: {
    fontSize: 16,
    color: '#666',
    marginBottom: 5,
  },
  message: {
    fontSize: 18,
    color: '#2e8b57',
    fontWeight: 'bold',
  }
});
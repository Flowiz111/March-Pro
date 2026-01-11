import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Container, Typography, Table, TableBody, TableCell, TableContainer, TableHead, TableRow, Paper, Button } from '@mui/material';

function App() {
  const [places, setPlaces] = useState([]);

  useEffect(() => {
    axios.get('http://localhost:8000/api/places/')
      .then(response => setPlaces(response.data))
      .catch(error => console.error(error));
  }, []);

  return (
    <Container>
      <Typography variant="h4" component="h1" gutterBottom>
        Gestion des Marchés Municipaux
      </Typography>
      <Typography variant="h6" gutterBottom>
        Places de Marché
      </Typography>
      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Numéro</TableCell>
              <TableCell>Type</TableCell>
              <TableCell>Superficie</TableCell>
              <TableCell>Disponible</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {places.map((place) => (
              <TableRow key={place.id}>
                <TableCell>{place.numero}</TableCell>
                <TableCell>{place.type_place}</TableCell>
                <TableCell>{place.superficie}</TableCell>
                <TableCell>{place.disponible ? 'Oui' : 'Non'}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Container>
  );
}

export default App;
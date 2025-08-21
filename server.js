/*
================================================================================
|                                                                              |
|   File: server.js (Metro Standalone Version)                                 |
|   Description: This server is configured for the metro announcement system.  |
|                It serves the generated audio files statically.               |
|                                                                              |
================================================================================
*/

const express = require('express');
const cors = require('cors');
const path = require('path');
const { generateAnnouncement, getStationsForLine } = require('./generate.js');

const app = express();
const port = 5002; // Using a different port to avoid conflicts

// --- Middleware ---
app.use(cors()); 
app.use(express.json());

// This line serves files from the 'public' folder, allowing clients
// to access the generated audio files.
app.use(express.static(path.join(__dirname, 'public')));

// --- API Routes ---
app.get('/', (req, res) => {
    res.send('Metro Announcement Backend is running!');
});

// Endpoint to get the list of stations for a given line
app.get('/api/stations/:line', (req, res) => {
    const line = req.params.line.toLowerCase();
    const stations = getStationsForLine(line);
    if (stations) {
        res.json(stations);
    } else {
        res.status(404).json({ error: 'Invalid metro line specified.' });
    }
});

// Endpoint to generate the announcement audio
app.post('/api/generate', generateAnnouncement);

// --- Start the Server ---
app.listen(port, () => {
    console.log(`Server is listening on http://localhost:${port}`);
});

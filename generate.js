/*
================================================================================
|                                                                              |
|   File: generate.js (Metro FFmpeg Version)                                   |
|   Description: This version uses FFmpeg to merge audio files into a single   |
|                file on the server, based on metro line and station.          |
|                                                                              |
================================================================================
*/
const { exec } = require('child_process');
const fs = require('fs');
const path = require('path');

// --- Station Data ---
const blueStations = [
    "Nagole", "Uppal", "Stadium", "NGRI", "Habsi Guda", "Taarnaka", "Mettu Guda",
    "Secundrabad East", "Parade Ground", "Paradise", "Rasul Pura", "Prakash Nagar",
    "Begam Pet", "Ameer Pet", "Madhura Nagar", "Yusaf Guda", "R5 Jubilee Hilss",
    "Jubilee Hilss Check Post", "Peddamma Gudi", "Madhapur", "Durgam Cheruvu",
    "Hitech City", "Rai Durg"
].reverse();

const redStations = [
    "Miyapur", "JNTU College", "KPHB Colony", "Kukatpally", "Balanagar", "Moosapet",
    "Bharat Nagar", "Erragadda", "ESI Hospital", "SR Nagar", "Ameer Ps`et", "Punjagutta",
    "Irrum Manzil", "Khairatabad", "Lakdikapul", "Assembly", "Nampally",
    "Gandhi Bhavan", "Osmania Medical College", "MG Bus Station", "Malakpet",
    "New Market", "Musarambagh", "Dilsukhnagar", "Chaitanyapuri", "Victoria Memorial",
    "LB Nagar"
];

const greenStations = [
    "JBS Parade Ground", "Secunderabad West", "Gandhi Hospital", "Musheerabad",
    "RTC Cross Roads", "Chikkadpally", "Narayanguda", "Sultan Bazar", "MG Bus Station"
];

// Helper function to get stations for a specific line
const getStationsForLine = (line) => {
    const lineMap = {
        blue: blueStations,
        red: redStations,
        green: greenStations,
    };
    return lineMap[line.toLowerCase()];
};

// --- Main Announcement Generation Function ---
const generateAnnouncement = async (req, res) => {
    const { metroType, selectedStation } = req.body;

    if (!metroType || !selectedStation) {
        return res.status(400).json({ error: "Missing required fields" });
    }

    // --- Build the list of audio file names based on Python logic ---
    const audioFileNames = [];
    const stationFile = `${selectedStation}.mp3`;

    const terminalStations = ["Rai Durg", "Miyapur", "LB Nagar", "JBS Parade Ground"];
    const interchangeGreen = ["Parade Ground", "MG Bus Station"];
    const interchangeBus = ["JBS Parade Ground"];
    const interchangeState = ["KPHB Colony", "Dilsukhnagar", "MG Bus Station"];
    const interchangeRail = ["Secundrabad East", "Secunderabad West", "Nampally"];

    if (selectedStation === "Ameer Pet" && metroType === "Blue") {
        audioFileNames.push("Tharuvathi.mp3", stationFile, "red_tel.mp3", "Thalupulu.mp3", "The Next.mp3", stationFile, "red_eng.mp3", "Doors.mp3", "Agalag.mp3", stationFile, "red_hindi.mp3", "Darwaje.mp3");
    } else if (selectedStation === "Ameer Pet" && metroType === "Red") {
        audioFileNames.push("Tharuvathi.mp3", stationFile, "blue_tel.mp3", "Thalupulu.mp3", "The Next.mp3", stationFile, "blue_eng.mp3", "Doors.mp3", "Agalag.mp3", stationFile, "blue_hindi.mp3", "Darwaje.mp3");
    } else if (terminalStations.includes(selectedStation)) {
        audioFileNames.push("Tharuvathi.mp3", stationFile, "Thalupulu.mp3", "last_tel.mp3", "The Next.mp3", stationFile, "Doors.mp3", "last_eng.mp3", "Agalag.mp3", stationFile, "Darwaje.mp3", "last_hindi.mp3");
    } else if (interchangeGreen.includes(selectedStation)) {
        audioFileNames.push("Tharuvathi.mp3", stationFile, "Thalupulu.mp3", "green_tel.mp3", "The Next.mp3", stationFile, "Doors.mp3", "green_eng.mp3", "Agalag.mp3", stationFile, "Darwaje.mp3", "green_hindi.mp3");
    } else if (interchangeBus.includes(selectedStation)) {
        audioFileNames.push("Tharuvathi.mp3", stationFile, "Thalupulu.mp3", "bus_tel.mp3", "The Next.mp3", stationFile, "Doors.mp3", "bus_eng.mp3", "Agalag.mp3", stationFile, "Darwaje.mp3", "bus_hindi.mp3");
    } else if (interchangeState.includes(selectedStation)) {
        audioFileNames.push("Tharuvathi.mp3", stationFile, "Thalupulu.mp3", "state_tel.mp3", "The Next.mp3", stationFile, "Doors.mp3", "state_eng.mp3", "Agalag.mp3", stationFile, "Darwaje.mp3", "state_hin.mp3");
    } else if (interchangeRail.includes(selectedStation)) {
        audioFileNames.push("Tharuvathi.mp3", stationFile, "Thalupulu.mp3", "rail_tel.mp3", "The Next.mp3", stationFile, "Doors.mp3", "rail_eng.mp3", "Agalag.mp3", stationFile, "Darwaje.mp3", "rail_hin.mp3");
    } else {
        audioFileNames.push("Tharuvathi.mp3", stationFile, "Thalupulu.mp3", "The Next.mp3", stationFile, "Doors.mp3", "Agalag.mp3", stationFile, "Darwaje.mp3");
    }

    // --- Use FFmpeg to merge the audio files ---
    const audioFilesDir = path.join(__dirname, 'audio_files');
    const outputDir = path.join(__dirname, 'public', 'announcements');
    if (!fs.existsSync(outputDir)) {
        fs.mkdirSync(outputDir, { recursive: true });
    }

    const outputFileName = `ANNC_${selectedStation.replace(/ /g, '_')}_${Date.now()}.mp3`;
    const outputFilePath = path.join(outputDir, outputFileName);
    const listFileName = `audio_list_${Date.now()}.txt`;
    const listFilePath = path.join(__dirname, listFileName);
    
    const audioFilePaths = audioFileNames.map(file => path.join(audioFilesDir, file));
    const validFiles = audioFilePaths.filter(file => fs.existsSync(file));
    
    if (validFiles.length !== audioFilePaths.length) {
        const missingFiles = audioFilePaths.filter(file => !fs.existsSync(file));
        console.warn("Warning: The following audio files are missing:", missingFiles);
    }
    
    const fileContent = validFiles.map(file => `file '${file.replace(/\\/g, '/')}'`).join('\n');
    fs.writeFileSync(listFilePath, fileContent);

    const command = `ffmpeg -y -f concat -safe 0 -i "${listFilePath}" -c copy "${outputFilePath}"`;

    exec(command, (error, stdout, stderr) => {
        fs.unlinkSync(listFilePath);

        if (error) {
            console.error(`FFmpeg Error: ${stderr}`);
            return res.status(500).json({ error: 'Failed to generate announcement audio.' });
        }
        
        res.json({
            audioUrl: `/announcements/${outputFileName}`
        });
    });
};

module.exports = { generateAnnouncement, getStationsForLine };

import gradio as gr
import os
import subprocess

# Metro line station lists
blue_stations = [
    "Nagole", "Uppal", "Stadium", "NGRI", "Habsi Guda", "Taarnaka", "Mettu Guda",
    "Secundrabad East", "Parade Ground", "Paradise", "Rasul Pura", "Prakash Nagar",
    "Begam Pet", "Ameer Pet", "Madhura Nagar", "Yusaf Guda", "R5 Jubilee Hilss",
    "Jubilee Hilss Check Post", "Peddamma Gudi", "Madhapur", "Durgam Cheruvu",
    "Hitech City", "Rai Durg"
][::-1]

red_stations = [
    "Miyapur", "JNTU College", "KPHB Colony", "Kukatpally", "Balanagar", "Moosapet",
    "Bharat Nagar", "Erragadda", "ESI Hospital", "SR Nagar", "Ameer pet", "Punjagutta",
    "Irrum Manzil", "Khairatabad", "Lakdikapul", "Assembly", "Nampally",
    "Gandhi Bhavan", "Osmania Medical College", "MG Bus Station", "Malakpet",
    "New Market", "Musarambagh", "Dilsukhnagar", "Chaitanyapuri", "Victoria Memorial",
    "LB Nagar"
]

green_stations = [
    "JBS Parade Ground", "Secunderabad West", "Gandhi Hospital", "Musheerabad",
    "RTC Cross Roads", "Chikkadpally", "Narayanguda", "Sultan Bazar", "MG Bus Station"
]

def merge(audios, output_file):
    command = ["ffmpeg"]
    for f in audios:
        command.extend(["-i", f])

    filter_complex = f"[0]concat=n={len(audios)}:v=0:a=1[out]"
    command.extend(["-filter_complex", filter_complex, "-map", "[out]", "-y", output_file])

    try:
        subprocess.run(command, check=True)
        return output_file
    except subprocess.CalledProcessError as e:
        return f"FFmpeg error: {str(e)}"

def generate_announcement(metro_type, selected_station):
    stations = {
        "Blue": blue_stations,
        "Red": red_stations,
        "Green": green_stations
    }[metro_type]

    station = f"{selected_station}.mp3"

    if selected_station == "Ameer Pet" and metro_type=="Blue" :
        audios = ["Tharuvathi.mp3", station, "red_tel.mp3", "Thalupulu.mp3", "The Next.mp3",
                  station, "red_eng.mp3", "Doors.mp3", "Agalag.mp3", station, "red_hindi.mp3", "Darwaje.mp3"]
    elif selected_station == "Ameer Pet" and metro_type=="Red" :
        audios = ["Tharuvathi.mp3", station, "blue_tel.mp3", "Thalupulu.mp3", "The Next.mp3",
                  station, "blue_eng.mp3", "Doors.mp3", "Agalag.mp3", station, "blue_eng.mp3", "Darwaje.mp3"]
    
        
    elif selected_station in ["Rai Durg","Miyapur","LB Nagar","Rai Durg","JBS Parade Ground"]:
        audios = ["Tharuvathi.mp3", station, "Thalupulu.mp3", "last_tel.mp3", "The Next.mp3",
                  station, "Doors.mp3", "last_eng.mp3", "Agalag.mp3", station, "Darwaje.mp3", "last_hindi.mp3"]
    elif selected_station in ["Parade Ground" ,"MG Bus Station"]:
        audios = ["Tharuvathi.mp3", station, "Thalupulu.mp3", "green_tel.mp3", "The Next.mp3",
                  station, "Doors.mp3", "green_eng.mp3", "Agalag.mp3", station, "Darwaje.mp3", "green_hindi.mp3"]
    elif selected_station in ["JBS Parade Ground"]:
        audios = ["Tharuvathi.mp3", station, "Thalupulu.mp3", "bus_tel.mp3", "The Next.mp3",
                  station, "Doors.mp3", "bus_eng.mp3", "Agalag.mp3", station, "Darwaje.mp3", "bus_hindi.mp3"]
    elif selected_station in ["KPHB Colony","Dilsukhnagar","MG Bus Station"]:
        audios = ["Tharuvathi.mp3", station, "Thalupulu.mp3", "state_tel.mp3", "The Next.mp3", station, "Doors.mp3", "state_eng.mp3", "Agalag.mp3", station, "Darwaje.mp3", "state_hin.mp3"]
    elif selected_station in ["Secundrabad East","Secunderabad West","Nampally"]:
        audios = ["Tharuvathi.mp3", station, "Thalupulu.mp3", "rail_tel.mp3", "The Next.mp3",
                  station, "Doors.mp3", "rail_eng.mp3", "Agalag.mp3", station, "Darwaje.mp3", "rail_hin.mp3"]
    else:
        audios = ["Tharuvathi.mp3", station, "Thalupulu.mp3", "The Next.mp3",
                  station, "Doors.mp3", "Agalag.mp3", station, "Darwaje.mp3"]

    output_file = f"ANNC_{selected_station}.mp3"
    return merge(audios, output_file)

# Gradio Interface
with gr.Blocks() as demo:
    gr.Markdown("## Hyderabad Metro Announcement System")

    metro_type_dropdown = gr.Dropdown(
        label="Select Metro Line:",
        choices=["Blue", "Red", "Green"],
        value="Blue"
    )

    station_dropdown = gr.Dropdown(
        label="Select Station:",
        choices=blue_stations,
        value=blue_stations[0]
    )

    def update_stations(metro_type):
        return gr.update(choices={
            "Blue": blue_stations,
            "Red": red_stations,
            "Green": green_stations
        }[metro_type], value={
            "Blue": blue_stations[0],
            "Red": red_stations[0],
            "Green": green_stations[0]
        }[metro_type])

    metro_type_dropdown.change(update_stations, inputs=metro_type_dropdown, outputs=station_dropdown)

    output = gr.Audio(label="Generated Announcement", type="filepath")
    play_button = gr.Button("Generate Announcement")

    play_button.click(generate_announcement, inputs=[metro_type_dropdown, station_dropdown], outputs=output)

# Launch the app
demo.launch(share=True)

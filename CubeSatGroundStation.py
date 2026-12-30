import streamlit as st
import serial
import time



# Function to open the serial port
def open_serial_port(port='COM6', baudrate=9600):
    if 'SerialObj' not in st.session_state or not st.session_state.SerialObj.isOpen():
        try:
            st.session_state.SerialObj = serial.Serial(port, baudrate=baudrate, timeout=1)
            time.sleep(2)  # Allow time for the connection to be established
            st.session_state.SerialObj.flushInput()
            st.session_state.SerialObj.flushOutput()
            return "Serial port opened successfully."
        except Exception as e:
            return f"Failed to open serial port: {e}"
    else:
        return "Serial port is already open."


# Function to close the serial port
def close_serial_port():
    if 'SerialObj' in st.session_state and st.session_state.SerialObj.isOpen():
        st.session_state.SerialObj.close()
        return "Serial port closed."
    else:
        return "Serial port is already closed."


# Function to write data to the serial port
def write_serial_port(data):
    if 'SerialObj' in st.session_state and st.session_state.SerialObj.isOpen():
        try:
            st.session_state.SerialObj.write(data.encode('ascii'))
            return f"Data sent: {data}"
        except Exception as e:
            return f"Failed to send data: {e}"
    else:
        return "Serial port is not open."


# Function to read data from the serial port
def read_serial_port():
    if 'SerialObj' in st.session_state and st.session_state.SerialObj.isOpen():
        if st.session_state.SerialObj.inWaiting() > 0:  # Check if there's data to read
            data = st.session_state.SerialObj.read(st.session_state.SerialObj.inWaiting()).decode('ascii').rstrip()
            return data
    return "None"


# Styled title with background color
st.markdown(
    """
    <div style="background-color:#4CAF50;padding:10px;border-radius:5px">
        <h1 style="color:white;text-align:center;">CUBE SAT-GROUND STATION</h1>
    </div>
    """,
    unsafe_allow_html=True
)

# Add CSS to increase button size
st.markdown("""
    <style>
       body {
        background-image: url('https://www.istockphoto.com/photo/communication-satellite-orbiting-earth-gm466727938-59917816');  /* Replace with your image URL */
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }

    .stButton > button {
        height: 60px;
        width: 220px;
        font-size: 18px;
    }
    </style>
    """, unsafe_allow_html=True)

# Main layout with two main columns: left for command buttons, right for container
main_col, right_col = st.columns([3, 1])  # Main column wider than right column

# Serial port control container on the right side
with right_col:
    st.write("**Serial Port Controls**")
    with st.container():
        if st.button("Open Serial Port"):
            message = open_serial_port()
            st.success(message)

        if st.button("Close Serial Port"):
            message = close_serial_port()
            st.info(message)

# Position the High Priority checkbox below the Serial Port Controls
high_priority = st.checkbox("High Priority", help="Select for high-priority commands")

# Response text area
response_text = ""

# Command buttons on the left side in two columns
st.write("**Command Controls**")
with main_col:
    col1, col2 = st.columns(2)

    with col1:
        if st.button("TEMP"):
            command = "*HP:TEMPER#" if high_priority else "*LP:TEMPER#"
            response_text = write_serial_port(command)
            t_end = round(time.time()) + 30   # for 10second
            diff_time = t_end - round(time.time())
            while diff_time > 0:
                diff_time = t_end - round(time.time())
                print(diff_time)
                message = read_serial_port()
                print(message)
                if message != "None":
                    if message == "No Acknowledge" or message == "Acknowledge":
                        diff_time = 0
                    response_text += "\nResponse: " + message
                time.sleep(1)

        if st.button("HUM"):
            command = "*HP:HUMID#" if high_priority else "*LP:HUMID#"
            response_text = write_serial_port(command)
            t_end = round(time.time()) + 30   # for 10second
            diff_time = t_end - round(time.time())
            while diff_time > 0:
                diff_time = t_end - round(time.time())
                print(diff_time)
                message = read_serial_port()
                print(message)
                if message != "None":
                    if message == "No Acknowledge" or message == "Acknowledge":
                        diff_time = 0
                    response_text += "\nResponse: " + message
                time.sleep(1)

        if st.button("ORIE"):
            command = "*HP:ORIENT#" if high_priority else "*LP:ORIENT#"
            response_text = write_serial_port(command)
            t_end = round(time.time()) + 30   # for 10second
            diff_time = t_end - round(time.time())
            while diff_time > 0:
                diff_time = t_end - round(time.time())
                print(diff_time)
                message = read_serial_port()
                print(message)
                if message != "None":
                    if message == "No Acknowledge" or message == "Acknowledge":
                        diff_time = 0
                    response_text += "\nResponse: " + message
                time.sleep(1)

    with col2:
        if st.button("CONT_TEMP"):
            command = "*HP:CONTEMP#" if high_priority else "*LP:CONTEMP#"
            response_text = write_serial_port(command)
            t_end = round(time.time()) + 30   # for 10second
            diff_time = t_end - round(time.time())
            while diff_time > 0:
                diff_time = t_end - round(time.time())
                print(diff_time)
                message = read_serial_port()
                print(message)
                if message != "None":
                    if message == "No Acknowledge" or message == "Acknowledge":
                        diff_time = 0
                    response_text += "\nResponse: " + message
                time.sleep(1)

        if st.button("CONT_HUM"):
            command = "*HP:CONHUM#" if high_priority else "*LP:CONHUM#"
            response_text = write_serial_port(command)
            t_end = round(time.time()) + 30   # for 10second
            diff_time = t_end - round(time.time())
            while diff_time > 0:
                diff_time = t_end - round(time.time())
                print(diff_time)
                message = read_serial_port()
                print(message)
                if message != "None":
                    if message == "No Acknowledge" or message == "Acknowledge":
                        diff_time = 0
                    response_text += "\nResponse: " + message
                time.sleep(1)

        if st.button("CONT_ORIE"):
            command = "*HP:ORI#" if high_priority else "*LP:ORI#"
            response_text = write_serial_port(command)
            t_end = round(time.time()) + 30   # for 10second
            diff_time = t_end - round(time.time())
            while diff_time > 0:
                diff_time = t_end - round(time.time())
                print(diff_time)
                message = read_serial_port()
                print(message)
                if message != "None":
                    if message == "No Acknowledge" or message == "Acknowledge":
                        diff_time = 0
                    response_text += "\nResponse: " + message
                time.sleep(1)

# Display the response in a text area
st.text_area("Response from Serial Port", response_text, height=100)

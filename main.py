import streamlit as st



def main():
    st.title("Hello, Streamlit!")
    st.write("This is a simple Streamlit application.")
    choice = st.radio("Choose an option:", ["Option 1", "Option 2", "Option 3"])
    if choice == "Option 1":
        print("Congrats you have found the secret button!")
    elif choice == "Option 2":
        print("YOU CHOSE THE WRONG BUTTON")
    elif choice == "Option 3":
        print("This is the last option")
    

if __name__ == "__main__":
    main()

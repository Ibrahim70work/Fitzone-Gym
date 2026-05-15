import streamlit as st
import requests
from pathlib import Path

st.set_page_config(page_title="FITZONE Gym", layout="wide")

# Load existing CSS so the app looks similar to your site
css_path = Path("styles.css")
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

st.markdown("""
<div class="navbar">
  <div class="fit"></div>
  <div class="logo">FITZONE</div>
  <div style="margin-left:20px;display:flex;gap:10px;color:white"> <a href="#home" class="items">Home</a> <a href="#aboutus" class="items">About</a> <a href="#services" class="items">Services</a> </div>
  <div style="margin-left:auto;display:flex;align-items:center;gap:10px"><button class="login">Login</button><i class="fa-solid fa-user"></i></div>
</div>
<div id="home" class="headerbackground">
  <div style="padding:40px 40px;color:white">
    <div class="heading1">BEGIN YOUR</div>
    <div class="heading">FITNESS JOURNEY</div>
    <div style="margin-top:20px">
      <button class="hbutton1">Explore more</button>
      <a href="#contact"><button class="hbutton2">Get in Touch</button></a>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="aboutusouter">
  <div class="aboutimages">
    <div class="aboutusimage1"></div>
    <div class="aboutusimage2"></div>
    <div class="aboutusimage3"></div>
  </div>
  <div class="aboutus">
    <div class="head">About Us</div>
    <div class="text">Welcome to The Eagle Gym, where strength, agility, and perseverance soar to new heights! Our state-of-the-art facility is designed for those who are ready to push their limits and achieve their fitness goals.</div>
    <button class="learnmore">Learn More</button>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div id="services" class="servicesout">
  <div class="serviceshead">Our Services</div>
  <div class="services">
    <div class="services1" style="background-image: url(https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTYtweCE-YFcLAmZlmcvpN97ki8qJpFA-jsRA&s);"><h2>YOGA</h2></div>
    <div class="services1" style="background-image: url(https://w0.peakpx.com/wallpaper/995/802/HD-wallpaper-bodybuilder-andrei-deiu-dark-background-fitness-model-men-physique-bodybuilder.jpg);"><h2>BODYBUILDING</h2></div>
    <div class="services1" style="background-image: url(https://img.etimg.com/thumb/msid-91740413,width-900,height-1200,resizemode-6.cms);"><h2>FITNESS</h2></div>
    <div class="services1" style="background-image: url(https://static1.bigstockphoto.com/5/8/1/large1500/185748493.jpg);"><h2>CARDIO</h2></div>
  </div>
  <button class="servicesbutton">Learn More</button>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="head1"><h1>Meet Our Expert Trainers</h1></div>
<div class="container">
  <div class="instruc-card">
    <img src="https://i.postimg.cc/8cWd5tH9/trainer-11.webp">
    <h3>Mark Thompson</h3>
    <p>Specializes in training programs and multi-coaching.</p>
  </div>
  <div class="instruc-card">
    <img src="https://i.postimg.cc/c1QXdLbH/trainer-12.jpg">
    <h3>Leslie Alexander</h3>
    <p>Expert in group fitness classes and strength conditioning.</p>
  </div>
  <div class="instruc-card">
    <img src="https://i.postimg.cc/Vv66Z6SR/trainer-13.webp">
    <h3>Cameron Williamson</h3>
    <p>Focuses on strength training and sports performance.</p>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="head4"><h1>Choose the Perfect Membership Package for you</h1></div>
<div class="pricing-container">
  <div class="pricing-card basic"><h2>Basic</h2><p class="price">$30</p><ul><li>Access to Gym Facilities</li><li>Unlimited Gym Access</li></ul><a href="register"><button class="btn-register">Register Now</button></a></div>
  <div class="pricing-card premium"><h2>Premium</h2><p class="price">$50</p><ul><li>Personalized Training Plan</li><li>Monthly Fitness Assessment</li></ul><a href="register"><button class="btn-register">Register Now</button></a></div>
  <div class="pricing-card elite"><h2>Elite</h2><p class="price">$80</p><ul><li>Nutrition Consultation</li><li>Access to VIP Lounge</li></ul><a href="register"><button class="btn-register">Register Now</button></a></div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div id="contact" class="container2">
  <div class="text-content">
    <h1 class="head5">YOU'RE ONE BUTTON AWAY</h1>
    <h1 class="head52">TO MEET YOUR BETTER SELF!</h1>
    <p class="para-text">We’d love to hear from you! Whether you have a question, feedback, or just want to say hello, feel free to drop us a line.</p>
  </div>
  <div class="form">
    <!-- Streamlit will render the interactive form below -->
  </div>
</div>
""", unsafe_allow_html=True)

st.write("")

with st.form(key='contact_form'):
    st.subheader('Contact / Register')
    name = st.text_input('Your Name')
    phone = st.text_input('Your Mobile No.')
    message = st.text_area('Write your message here...', height=150)
    submit = st.form_submit_button('Send')

    if submit:
        payload = {
            'access_key': '9ac3afa8-c7cb-4082-94e0-72ff866c5d66',
            'name': name,
            'phone': phone,
            'message': message
        }
        try:
            r = requests.post('https://api.web3forms.com/submit', data=payload, timeout=10)
            if r.status_code == 200:
                st.success('Message sent successfully — thank you!')
            else:
                st.error('Failed to send message. Please try again later.')
        except Exception as e:
            st.error(f'Error sending message: {e}')

st.markdown("""
<footer>
  <div class="footerouter">
    <div class="logo2">FITZONE
      <p class="textfooter">Unlock your ultimate fitness potential with us. Stop wishing, start achieving.</p>
    </div>
    <div class="quicklinks">
      <div style="color:white">Quick links</div>
      <div><a href="#home" class="items">Home</a></div>
      <div><a href="#aboutus" class="items">About</a></div>
    </div>
    <div class="quickcontact">
      <div>Quick Contact</div>
      <div><i class="fa-solid fa-location-dot"></i> stjoshap,tolochowki,delux colony</div>
      <div><i class="fa-solid fa-phone"></i> +91 7671901101</div>
      <div><i class="fa-solid fa-envelope"></i> sqavi037@gmail.com</div>
    </div>
  </div>
</footer>
""", unsafe_allow_html=True)

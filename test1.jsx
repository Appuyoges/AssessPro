import React, { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import './HomePage.css';

export default function Main() {
  const navigate = useNavigate();

  const Trainer = () => {
    console.log('Trainer button clicked');
    navigate('Login'); // Navigate to the trainer's login page
  };

  const Trainee = () => {
    console.log('Trainee button clicked');
    navigate('StudentLogin'); // Navigate to the trainee's login page
  };

  // Load Google Translate widget script
  useEffect(() => {
    const script = document.createElement('script');
    script.src = 'https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit';
    script.async = true;
    document.body.appendChild(script);

    window.googleTranslateElementInit = () => {
      new window.google.translate.TranslateElement({
        pageLanguage: 'en',
        includedLanguages: 'hi,bn,te,mr,ta,gu,ur,ml,kn,pa,as,or,sa', // Add Indian languages including Urdu
        layout: window.google.translate.TranslateElement.InlineLayout.SIMPLE,
      }, 'google_translate_element');
    };

    return () => {
      const scriptTag = document.querySelector('script[src="https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit"]');
      if (scriptTag) {
        scriptTag.remove();
      }
    };
  }, []);

  return (
    
    <div className="main-container w-[calc(100%*var(--rpx))] h-[calc(722*var(--rpx))] relative overflow-hidden shadow-[0_calc(4*var(--rpx))_calc(4*var(--rpx))_0_rgba(0,0,0,0.25)] mx-auto my-0">
      
      {/* Background images */}
      <div className="bg-image top-image w-[calc(1553*var(--rpx))] h-[calc(856*var(--rpx))] bg-[url(src/HomePage/assets/images/c7d02cad-54a6-4651-bbac-396f95a45df3.png)] bg-cover bg-no-repeat absolute top-[calc(-372*var(--rpx))] left-[calc(-17*var(--rpx))]" />
      <div className="bg-image bottom-image w-[calc(1640*var(--rpx))] h-[calc(226*var(--rpx))] bg-[url(src/HomePage/assets/images/d8e96ae3-4aa6-47c3-a4f4-1cc7959f3742.png)] bg-cover bg-no-repeat absolute top-[calc(345*var(--rpx))] left-[calc(-98*var(--rpx))] z-[1]" />
      
      {/* Logo */}
      <div className="logo w-[calc(350*var(--rpx))] h-[calc(372*var(--rpx))] bg-[url(src/HomePage/assets/images/CFLogo.png)] bg-cover bg-no-repeat rounded-[calc(18*var(--rpx))] absolute top-[calc(29*var(--rpx))] left-[calc(540*var(--rpx))] z-[14]" />
      
      {/* Main content box */}
      <div className="main-box w-[calc(1356*var(--rpx))] h-[calc(726*var(--rpx))] bg-transparent rounded-[calc(52*var(--rpx))] border-[calc(15*var(--rpx))] border-[rgba(255,255,255,0.23)] absolute top-[calc(48*var(--rpx))] left-[calc(59*var(--rpx))] z-[1]">
        <div className="content w-full h-full relative z-[2]">
          <div className="main-content w-[calc(816*var(--rpx))] h-[calc(262*var(--rpx))] relative z-[13] mt-[calc(363*var(--rpx))] mx-auto">
            <div className="skillindia w-[calc(290*var(--rpx))] h-[calc(231*var(--rpx))] bg-[url(src/HomePage/assets/images/Skillindia.png)] bg-cover bg-no-repeat absolute top-[calc(-80*var(--rpx))] left-[calc(235*var(--rpx))]" />
            <div id="google_translate_element" className="google-translate-widget mt-1 mx-auto"></div>
            {/* Trainee Button */}
            <div className="trainee w-[calc(202*var(--rpx))] h-[calc(190*var(--rpx))] bg-[url(src/HomePage/assets/images/TraineeBG.png)] bg-cover bg-no-repeat rounded-[calc(50*var(--rpx))] absolute top-[calc(10*var(--rpx))] left-[calc(614*var(--rpx))] z-[6]">
              <button 
                onClick={Trainee} 
                className="trainee-btn w-[calc(149*var(--rpx))] h-[calc(156*var(--rpx))] bg-[url(src/HomePage/assets/images/reading.gif)] bg-cover bg-no-repeat rounded-[calc(75*var(--rpx))] relative z-[9] mt-[calc(23*var(--rpx))] left-7 mx-auto transition-transform transform hover:scale-110 hover:opacity-90 duration-300 ease-in-out"
              >
                <img 
                  src="src/HomePage/assets/images/reading.gif" 
                  alt="Trainee GIF" 
                  className="w-full h-full object-cover rounded-[calc(75*var(--rpx))]" 
                />
              </button>
            </div>
            
            {/* Trainer Button */}
            <div className="trainer w-[calc(202*var(--rpx))] h-[calc(190*var(--rpx))] bg-[url(src/HomePage/assets/images/TrainerBG.png)] bg-cover bg-no-repeat rounded-[calc(50*var(--rpx))] absolute top-[calc(10*var(--rpx))] left-0 z-[4]">
              <button 
                onClick={Trainer} 
                className="trainer-btn w-[calc(149*var(--rpx))] h-[calc(156*var(--rpx))] bg-[url(src/HomePage/assets/images/training.gif)] bg-cover bg-no-repeat rounded-[calc(75*var(--rpx))] relative z-[10] mt-[calc(20*var(--rpx))] left-7 mx-auto transition-transform transform hover:scale-110 hover:opacity-90 duration-300 ease-in-out"
              >
                <img 
                  src="src/HomePage/assets/images/training.gif" 
                  alt="Trainer GIF" 
                  className="w-full h-full object-cover rounded-[calc(75*var(--rpx))]" 
                />
              </button>
            </div>
          </div>

          {/* Footer buttons */}
          <div className="footer-buttons flex w-[calc(816*var(--rpx))] h-[calc(59*var(--rpx))] justify-between items-center relative z-[8] mt-[calc(23*var(--rpx))] mx-auto">
            <button 
              onClick={Trainer} 
              className="footer-btn trainer-footer w-[calc(202*var(--rpx))] h-[calc(59*var(--rpx))] shrink-0 bg-cover bg-no-repeat rounded-[calc(50*var(--rpx))] border-none relative shadow-[0_calc(4*var(--rpx))_calc(4*var(--rpx))_0_rgba(0,0,0,0.25)] z-[7] mt-[calc(-150*var(--rpx))] mx-[calc(1*var(--rpx))] transition-transform transform hover:scale-105 hover:opacity-85 duration-300 ease-in-out"
            >
              <div className="footer-btn-img w-full h-full bg-[url(src/HomePage/assets/images/6eed90be-d651-4f0f-a4f3-8049cf04e13c.png)] bg-cover bg-no-repeat " />
              <div className="footer-btn-overlay w-full h-full bg-[url(src/HomePage/assets/images/8b51307ad15a8acd70b30b2c00f06746bc1b49c5.png)] bg-cover bg-no-repeat relative z-[12] mt-[calc(-55*var(--rpx))] mr-0 mb-0 ml-[calc(4*var(--rpx))]" />
            </button>
            
            <button 
              onClick={Trainee} 
              className="footer-btn trainee-footer w-[calc(202*var(--rpx))] h-[calc(59*var(--rpx))] shrink-0 bg-cover bg-no-repeat rounded-[calc(50*var(--rpx))] border-none relative shadow-[0_calc(4*var(--rpx))_calc(4*var(--rpx))_0_rgba(0,0,0,0.25)] z-[8] mt-[calc(-150*var(--rpx))] mx-[calc(1*var(--rpx))] transition-transform transform hover:scale-105 hover:opacity-85 duration-300 ease-in-out"
            >
              <div className="footer-btn-img w-full h-full bg-[url(src/HomePage/assets/images/5aae08fc-ec4a-46a6-991a-b6a9b98f4fc6.png)] bg-cover bg-no-repeat" />
              <div className="footer-btn-overlay w-full h-full bg-[url(src/HomePage/assets/images/023c76cd2a399b2b3c3d4ffe7b0a82b712afdcbe.png)] bg-cover bg-no-repeat relative z-[12] mt-[calc(-55*var(--rpx))] mr-0 mb-0 ml-[calc(4*var(--rpx))]" />
            </button>
          </div>
          
          {/* Google Translate Widget */}
         
        </div>
      </div>
    </div>
  );
}

import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import './StudentLogin.css';

export default function Main() {
  const navigate = useNavigate();
  const Back = () => navigate('/');
  const navigateToRegister = () => navigate('/register');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [errors, setErrors] = useState({ email: '', password: '' });

  const emailRegex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;

  const handleLoginClick = async (e) => {
    e.preventDefault();

    let emailError = '';
    let passwordError = '';

    if (!email) {
      emailError = 'Email is required';
    } else if (!emailRegex.test(email)) {
      emailError = 'Please enter a valid email address';
    }

    if (!password) {
      passwordError = 'Password is required';
    }

    setErrors({ email: emailError, password: passwordError });

    if (!emailError && !passwordError) {
      setIsLoading(true);
      try {
        const response = await axios.post('http://localhost:5000/api/login', {
          email,
          password,
        }, { withCredentials: true });
        
        if (response.status === 200) {
          const user = response.data.user;
          navigate('/Dashboard', { state: { user } });
        }
      } catch (error) {
        alert('Invalid email or password.');
      } finally {
        setIsLoading(false);
      }
    }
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
        includedLanguages: 'hi,bn,te,mr,ta,gu,ur,ml,kn,pa,as,or,sa,sanskrit,ne,si', // Indian languages including classical languages and Urdu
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
    <>
      <meta charSet="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>Login Page</title>
      <div className="flex flex-col lg:flex-row min-h-screen">
        {/* Left Section */}
        <div className="bg-[#f5e6cc] lg:w-1/2 flex flex-col justify-center items-center p-0 relative">
          {/* Background Pattern */}
          <div className="absolute bottom-0 w-full ">
            <img
              src="src/StudentLogin/assets/images/bg.png"
              alt="Graduates Silhouette"
              className="w-full"
            />
          </div>
        </div>

        {/* Right Section */}
        <div className="bg-[#f8f4f1] lg:w-1/2 flex flex-col justify-center items-center p-10">
          <form className="w-full max-w-sm" onSubmit={handleLoginClick}>
            {/* Login Title */}
            <div className="flex items-center justify-center mb-8">
              <button onClick={Back} className="flex items-center">
                <img
                  src="src/StudentLogin/assets/images/login.png"
                  alt="Login Icon"
                  className="w-8 h-8 mr-2"
                />
              </button>
              <h2 className="text-2xl font-bold text-[#755c48]">LOGIN</h2>
            </div>

            {/* Email Input */}
            <div className="mb-6 relative">
              <label
                className="block text-sm font-medium text-[#755c48] mb-1"
                htmlFor="email"
              >
                <i className="far fa-envelope text-[#755c48] mr-2" />
                Email
              </label>
              <input
                type="email"
                id="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="Enter your email"
                className={`w-full border-b-2 ${errors.email ? 'border-red-500' : 'border-[#755c48]'} bg-transparent px-4 py-2 text-[#755c48] focus:outline-none focus:border-[#9e8c7c] email-input transition-all duration-300 ease-in-out`}
              />
              {/* Error Message */}
              {errors.email && <span className="absolute text-sm text-red-500 top-12">{errors.email}</span>}
            </div>

            <style
              dangerouslySetInnerHTML={{
                __html:
                  "\n          .email-input {\n            background-image: url('src/StudentLogin/assets/images/email.png');\n            background-position: 10px center;\n            background-repeat: no-repeat;\n            background-size: 40px 40px;\n            padding-left: 80px;\n          }\n        ",
              }}
            />

            {/* Password Input */}
            <div className="mb-6 relative">
              <label
                className="block text-sm font-medium text-[#755c48] mb-1"
                htmlFor="password"
              >
                <i className="fas fa-lock text-[#755c48] mr-2" />
                Password
              </label>
              <input
                type="password"
                id="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Enter your password"
                className={`w-full border-b-2 ${errors.password ? 'border-red-500' : 'border-[#755c48]'} bg-transparent px-4 py-2 text-[#755c48] focus:outline-none focus:border-[#9e8c7c] password-input transition-all duration-300 ease-in-out`}
              />
              {/* Error Message */}
              {errors.password && <span className="absolute text-sm text-red-500 top-12">{errors.password}</span>}
            </div>

            <style
              dangerouslySetInnerHTML={{
                __html:
                  "\n  .password-input {\n    background-image: url('src/StudentLogin/assets/images/password.png');\n    background-position: 10px center;\n    background-repeat: no-repeat;\n    background-size: 40px 40px;\n    padding-left: 80px;\n  }\n",
              }}
            />

            {/* Forgot Password */}
            <div className="flex justify-end mb-6">
              <a href="#" className="text-sm text-[#755c48] hover:underline">
                Forgot Password?
              </a>
            </div>

            {/* Login Button */}
            <button
              type="submit"
              className="w-full bg-[#755c48] text-white py-2 rounded-full hover:bg-[#9e8c7c] transition-all duration-300 ease-in-out flex items-center justify-center"
            >
              {isLoading ? (
                <div className="w-5 h-5 border-4 border-t-4 border-t-[#fff] border-[#755c48] rounded-full animate-spin" />
              ) : (
                'LOGIN'
              )}
            </button>

            {/* Divider */}
            <div className="mt-6 text-center text-gray-500">Or Login with</div>

            {/* Google Translate Widget */}
            <div id="google_translate_element" className="mt-4"></div>

            {/* Register Section */}
            <div className="mt-6 text-center">
              <p className="text-sm text-gray-500">
                Don't have an account?{' '}
                <button
                  onClick={navigateToRegister}
                  className="text-[#755c48] hover:underline"
                >
                  Register
                </button>
              </p>
            </div>
          </form>
        </div>
      </div>
    </>
  );
}

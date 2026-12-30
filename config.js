/* আন্তঃনগর — সাইটের সেটিং।
   firebase: Firebase কনসোল থেকে পাওয়া Web app config (এগুলো গোপন নয়, নিরাপত্তা আসে firestore.rules থেকে)।
   ntfy: নতুন অর্ডারের খবর ফোনে পাঠানোর টপিক (ntfy অ্যাপে এই নামে সাবস্ক্রাইব করুন)। বার্তায় ক্রেতার নাম/ফোন/ঠিকানা যায় না।
   form: নতুন অর্ডারের খবর Google Form-এ যায়, Form মালিকের Gmail-এ নোটিফিকেশন আসে (অর্ডার নম্বর, বই, মোট, ক্রেতার নাম/ফোন/ঠিকানা; উত্তর শুধু মালিকের অ্যাকাউন্টে দেখা যায়, ইমেইলে এসব যায় না)।
   fbPixel: Meta (ফেসবুক) পিক্সেলের নম্বর (শুধু সংখ্যা, গোপন নয়)। ফাঁকা থাকলে পিক্সেল বন্ধ থাকে।
   whatsapp: Firebase ব্যর্থ হলে অর্ডার এই নম্বরে WhatsApp-এ পাঠানোর বিকল্প। */
window.ND_CONFIG = {
  firebase: {
    apiKey: "AIzaSyAbll7aphIkRbvcisx_zr93YbEnbHet_7M",
    authDomain: "antahnagar.firebaseapp.com",
    projectId: "antahnagar",
    storageBucket: "antahnagar.firebasestorage.app",
    messagingSenderId: "242130648476",
    appId: "1:242130648476:web:8e14ba2f450fe8d5a55c59"
  },
  mail: { key: "293426af-5573-465a-a80c-3978c37c62a1", site: "আন্তঃনগর" }, // সরাসরি ইমেইল (Web3Forms; কী গোপন নয়): নতুন অর্ডারে নাম/ফোন/ঠিকানাসহ মেইল আসে
  ntfy: "",
  form: { id: "1FAIpQLSfxhTdWQh7iKhB4rws2tac30j08T-_a0AGGDAGb_10Zjskprg", entry: "entry.2114404393" },
  fbPixel: "1664224401370886",
  freeDelivery: 3000, // টাকার অঙ্ক (যেমন 1500): এর ওপরে অর্ডার হলে ডেলিভারি ফ্রি। 0 = বন্ধ
  bkash: "01823818887", // চাইলে আগাম বিকাশ নম্বর (শুধু লেখা দেখায়, কোনো পেমেন্ট নেয় না)। ফাঁকা = বন্ধ
  whatsapp: "8801823818887"
};

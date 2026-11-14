import streamlit as st
import random
import datetime
import base64

# 頁面基本設定
st.set_page_config(
    page_title="🌿 聖誕鬧鐘 🎄",
    page_icon="🌲",
    layout="centered"
)

# 輔助函數：將本地檔案（圖片/音樂）轉為 Base64 格式
def get_base64_of_bin_file(bin_file):
    try:
        with open(bin_file, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except:
        return ""

# 讀取本地圖片與音樂
green_bg_base64 = get_base64_of_bin_file("bg_green.jpg")
xmas_bg_base64 = get_base64_of_bin_file("bg_xmas.png")
xmas_tree_bg_base64 = get_base64_of_bin_file("bg_xmas_tree.jpg")

happy_audio_base64 = get_base64_of_bin_file("bgm_happy.mp3")
xmas_audio_base64 = get_base64_of_bin_file("bgm_xmas.mp3")

# 自訂精美溫馨風格 CSS
st.markdown("""
    <style>
    [data-testid="stSidebar"] {
        background-color: #16241b;
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
    [data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }
    .stButton>button {
        background-color: #2e5a44;
        color: white;
        border-radius: 12px;
        padding: 0.6rem 1.2rem;
        font-weight: bold;
        border: none;
        box-shadow: 0 4px 6px rgba(0,0,0,0.2);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #3b7458;
        color: #fff;
    }
    .card {
        background-color: rgba(255, 255, 255, 0.94);
        padding: 25px;
        border-radius: 16px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.25);
        margin-bottom: 20px;
        border: 1px solid rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
    }
    .christmas-card {
        background: rgba(15, 23, 42, 0.90);
        padding: 25px;
        border-radius: 16px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.6);
        margin-bottom: 20px;
        border: 2px dashed #f6e05e;
        backdrop-filter: blur(10px);
    }
    .title-text {
        color: #1e3d2f;
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-shadow: 0 2px 4px rgba(255,255,255,0.9);
    }
    .timer-box {
        background: rgba(255, 255, 255, 0.92);
        padding: 15px 25px;
        border-radius: 14px;
        display: inline-block;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        border: 2px solid #2e5a44;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# 初始化 session_state
if "show_tree_bg" not in st.session_state:
    st.session_state.show_tree_bg = False

# ==================== 多國語言資料字典 ====================
translations = {
    "繁體中文": {
        "nav_title": "🌿 導覽選單", "nav_select": "選擇一個溫馨小天地：",
        "menu_1": "🏠 綠意森林與倒數", "menu_2": "🌸 吉祥花語與解憂籤詩", "menu_3": "🎄 聖誕限定彩蛋專區",
        "music_title": "🎵 療癒音樂播放器", "music_toggle": "開啟背景音樂",
        "sidebar_info": "💡 專屬於你的無壓力療癒空間，隨時為你加油打氣！",
        "home_title": "🌿 歡迎來到你的專屬綠意小天地",
        "home_desc": "這裡是那位大人送給你的領地，此處沒有惱人的壓力，也沒有煩人的雜音，只有屬於你的空間、好心情與溫暖陪伴，靜靜等待那位大人的出現吧！",
        "quote_title": "✨ 那位大人對你說",
        "quote_text": "「不管是面對此時的困境，亦是未來的星辰大海，慢慢來、照著自己的節奏，你一直都很棒，也很有才華。」",
        "timer_title": "⏳ 距離那位沉睡的大人甦醒還有...",
        "timer_unit_d": "天", "timer_unit_h": "小時", "timer_unit_m": "分",
        "timer_footer": "讓我們一起期待接下來溫馨的冬日時光吧！",
        "flower_title": "🌸 吉祥花語與解憂籤詩",
        "flower_desc": "此地種滿各種具有深刻意義的花朵，請挑選一株帶著美好寓意與吉祥花語的植物，為你今天的生活帶來滿滿的好運！",
        "flower_btn": "🎲 抽取今日的花朵", "flower_result": "抽到的是：", "flower_lang": "✨ 吉祥花語", "flower_fortune": "運勢", "flower_msg": "專屬祝福小語",
        "xmas_title": "🎄 聖誕節限定 BONUS",
        "xmas_desc": "歡迎來到冬日限定的雪景森林！點擊下方按鈕，點亮屬於妳的聖誕節與聖誕佬的祝福。",
        "xmas_btn": "🌟 點亮聖誕節的祝願",
        "xmas_box_title": "🎁 來自 聖誕佬 的通知",
        "xmas_box_text": "「喔吼吼吼吼！是你把我喚醒的吧！希望這座專屬於你的綠意森林與這些玩意，能在這個冬日為你帶來暖洋洋的陪伴。喔吼吼吼吼！不管是想安穩度日，亦或是未來的任何旅途，聖誕佬一定會大力支持你噠！Merry Christmas & Happy Every Day My child！ 🌲❄️✨」",
        "xmas_placeholder": "👆 點擊上方按鈕，喚醒雪花與那位沉睡中的大人吧！"
    },
    "简体中文": {
        "nav_title": "🌿 导航菜单", "nav_select": "选择一个温馨小天地：",
        "menu_1": "🏠 绿意森林与倒数", "menu_2": "🌸 吉祥花语与解忧签诗", "menu_3": "🎄 圣诞限定彩蛋专区",
        "music_title": "🎵 疗愈音乐播放器", "music_toggle": "开启背景音乐",
        "sidebar_info": "💡 专属于你的无压力疗愈空间，随时为你加油打气！",
        "home_title": "🌿 欢迎来到你的专属绿意小天地",
        "home_desc": "这里是那位大人送给你的领地，此处没有恼人的压力，也没有烦人的杂音，只有属于你的空间、好心情与温暖陪伴，静静等待那位大人的出现吧！",
        "quote_title": "✨ 那位大人对你说",
        "quote_text": "「不管是面对此时的困境，亦是未来的星辰大海，慢慢来、照着自己的节奏，你一直都很棒，也很有才华。」",
        "timer_title": "⏳ 距离那位沉睡的大人苏醒还有...",
        "timer_unit_d": "天", "timer_unit_h": "小时", "timer_unit_m": "分",
        "timer_footer": "让我们一起期待接下来温馨的冬日时光吧！",
        "flower_title": "🌸 吉祥花语与解忧签诗",
        "flower_desc": "此地种满各种具有深刻意义的花朵，请挑选一株带着美好寓意与吉祥花语的植物，为你今天的生活带来满满的好运！",
        "flower_btn": "🎲 抽取今日的花朵", "flower_result": "抽到的是：", "flower_lang": "✨ 吉祥花语", "flower_fortune": "运势", "flower_msg": "专属祝福小语",
        "xmas_title": "🎄 圣诞节限定 BONUS",
        "xmas_desc": "欢迎来到冬日限定的雪景森林！点击下方按钮，点亮属于妳的圣诞节与圣诞佬的祝福。",
        "xmas_btn": "🌟 点亮圣诞节的祝愿",
        "xmas_box_title": "🎁 来自 圣诞佬 的通知",
        "xmas_box_text": "「哦吼吼吼吼！是你把我唤醒的吧！希望这座专属于你的绿意森林与这些玩意，能在这个冬日为你带来暖洋洋的陪伴。哦吼吼吼吼！不管是想安稳度日，亦或是未来的任何旅途，圣诞佬一定会大力支持你哒！Merry Christmas & Happy Every Day My child！ 🌲❄️✨」",
        "xmas_placeholder": "👆 点击上方按钮，唤醒雪花与那位沉睡中的大人吧！"
    },
    "English": {
        "nav_title": "🌿 Navigation", "nav_select": "Select a cozy space:",
        "menu_1": "🏠 Green Forest & Countdown", "menu_2": "🌸 Floral Language & Fortune", "menu_3": "🎄 Christmas Special Easter Egg",
        "music_title": "🎵 Healing Music Player", "music_toggle": "Enable Background Music",
        "sidebar_info": "💡 Your stress-free healing space, cheering you on anytime!",
        "home_title": "🌿 Welcome to Your Exclusive Green Haven",
        "home_desc": "This is the territory given to you by that person. Here, there is no annoying pressure or noise—only your own space, good vibes, and warm companionship. Quietly wait for their arrival!",
        "quote_title": "✨ Words from That Person",
        "quote_text": "\"Whether facing current hardships or the sea of stars in the future, take your time and follow your own rhythm. You've always been amazing and incredibly talented.\"",
        "timer_title": "⏳ Time until the sleeping VIP awakens...",
        "timer_unit_d": "days", "timer_unit_h": "hrs", "timer_unit_m": "mins",
        "timer_footer": "Let's look forward to the cozy winter time ahead together!",
        "flower_title": "🌸 Floral Language & Fortune",
        "flower_desc": "Filled with deeply meaningful blooms, pick a plant with a wonderful blessing and floral language to bring you great luck today!",
        "flower_btn": "🎲 Draw Today's Flower", "flower_result": "You drew: ", "flower_lang": "✨ Floral Meaning", "flower_fortune": "Fortune", "flower_msg": "Exclusive Blessing",
        "xmas_title": "🎄 Christmas Limited BONUS",
        "xmas_desc": "Welcome to the winter snow-covered forest! Click the button below to light up your Christmas tree and Santa's blessings.",
        "xmas_btn": "🌟 Light Up Christmas Wishes",
        "xmas_box_title": "🎁 Notice from Santa",
        "xmas_box_text": "\"Ho ho ho ho! You woke me up, didn't you! May this exclusive green forest and these little wonders bring you cozy warmth this winter. Ho ho ho ho! Whether you want a peaceful life or adventures on any future journey, Santa will always strongly support you! Merry Christmas & Happy Every Day My child! 🌲❄️✨\"",
        "xmas_placeholder": "👆 Click the button above to awaken the snowflakes and the sleeping VIP!"
    },
    "日本語": {
        "nav_title": "🌿 メニュー", "nav_select": "癒しの空間を選択：",
        "menu_1": "🏠 緑の森とカウントダウン", "menu_2": "🌸 花言葉とおみくじ", "menu_3": "🎄 クリスマス限定イースターエッグ",
        "music_title": "🎵 ヒーリング音楽プレーヤー", "music_toggle": "BGMを再生する",
        "sidebar_info": "💡 あなただけのストレスフリーな癒しの空間。いつでも応援しています！",
        "home_title": "🌿 あなた専用の緑の楽園へようこそ",
        "home_desc": "ここは「あの人」から贈られた領地。嫌なプレッシャーも雑音もなく、あなただけの空間、良い気分、そして温かな陪伴だけがあります。あの人の登場を静かに待ちましょう！",
        "quote_title": "✨ あの人からのメッセージ",
        "quote_text": "「今の困難に直面するときも、未来の星の海に向かうときも、ゆっくり自分のペースで進んで。あなたはいつだって素晴らしく、才能に溢れています。」",
        "timer_title": "⏳ 眠っているあの人が目覚めるまで...",
        "timer_unit_d": "日", "timer_unit_h": "時間", "timer_unit_m": "分",
        "timer_footer": "温かな冬の時間を一緒に楽しみにしましょう！",
        "flower_title": "🌸 花言葉とおみくじ",
        "flower_desc": "深い意味を持つ花々が咲き誇る場所。素敵な意味を持つ植物を選んで、今日の幸運を引き寄せましょう！",
        "flower_btn": "🎲 本日の花を引く", "flower_result": "引いた花：", "flower_lang": "✨ 花言葉", "flower_fortune": "運勢", "flower_msg": "専用の祝福メッセージ",
        "xmas_title": "🎄 クリスマス限定 BONUS",
        "xmas_desc": "冬限定の雪景色へようこそ！下のボタンをクリックして、あなただけのクリスマスとサンタからの祝福を灯しましょう。",
        "xmas_btn": "🌟 クリスマスの願いを灯す",
        "xmas_box_title": "🎁 サンタクロースからの通知",
        "xmas_box_text": "「ホっホっホっ！私を目覚めさせたのは君だな！この緑の森とサプライズが、この冬君に温かい癒やしをもたらしますように。ホっホっホっ！平穏な日々を望むも、未来のどんな旅路も、サンタは全力で君を応援するぞ！Merry Christmas & Happy Every Day My child！ 🌲❄️✨」",
        "xmas_placeholder": "👆 上のボタンをクリックして、雪と眠るあの人を起こしましょう！"
    },
    "한국어": {
        "nav_title": "🌿 네비게이션", "nav_select": "아늑한 공간 선택:",
        "menu_1": "🏠 초록 숲과 카운트다운", "menu_2": "🌸 꽃말과 위로의 운세", "menu_3": "🎄 크리스마스 한정 이스터에그",
        "music_title": "🎵 힐링 음악 플레이어", "music_toggle": "배경음악 켜기",
        "sidebar_info": "💡 당신만을 위한 스트레스 없는 힐링 공간, 언제나 응원합니다!",
        "home_title": "🌿 전용 초록 쉼터에 오신 것을 환영합니다",
        "home_desc": "여기는 그분이 당신에게 준 영지입니다. 번거로운 압박이나 소음 없이 오직 당신만의 공간, 좋은 기분, 따뜻한 동행만 있으니 그분이 나타나기를 조용히 기다려보세요!",
        "quote_title": "✨ 그분이 당신에게 건네는 말",
        "quote_text": "\"지금의 시련이든 미래의 별바다이든 천천히 자신의 페이스대로 가세요. 당신은 언제나 멋지고 재능이 넘쳐요.\"",
        "timer_title": "⏳ 잠들어 있는 그분이 깨어날 때까지...",
        "timer_unit_d": "일", "timer_unit_h": "시간", "timer_unit_m": "분",
        "timer_footer": "다가올 따뜻한 겨울을 함께 기대해 봐요!",
        "flower_title": "🌸 꽃말과 위로의 운세",
        "flower_desc": "깊은 뜻을 가진 꽃들로 가득한 곳. 아름다운 의미가 담긴 식물을 골라 오늘 하루 행운을 더해보세요!",
        "flower_btn": "🎲 오늘의 꽃 뽑기", "flower_result": "뽑은 꽃: ", "flower_lang": "✨ 꽃말", "flower_fortune": "운세", "flower_msg": "전용 축복 메시지",
        "xmas_title": "🎄 크리스마스 한정 BONUS",
        "xmas_desc": "겨울 한정 눈 덮인 숲에 오신 것을 환영합니다! 아래 버튼을 눌러 당신만의 크리스마스와 산타의 축복을 밝혀보세요.",
        "xmas_btn": "🌟 크리스마스 소원 밝히기",
        "xmas_box_title": "🎁 산타클로스의 알림",
        "xmas_box_text": "\"오호호호! 나를 깨운 건 너구나! 이 초록 숲과 작은 선물들이 이번 겨울 너에게 따뜻한 위로가 되길 바란다. 오호호호! 평온한 삶을 원하든 미래의 어떤 여정이든 산타가 든든하게 응원할게! Merry Christmas & Happy Every Day My child! 🌲❄️✨\"",
        "xmas_placeholder": "👆 위 버튼을 눌러 눈꽃과 잠든 그분을 깨워주세요!"
    },
    "Tiếng Việt": {
        "nav_title": "🌿 Menu điều hướng", "nav_select": "Chọn một không gian ấm áp:",
        "menu_1": "🏠 Rừng xanh & Đếm ngược", "menu_2": "🌸 Ngôn ngữ hoa & Lời chúc", "menu_3": "🎄 Trứng Phục Sinh Giáng Sinh",
        "music_title": "🎵 Trình phát nhạc thư giãn", "music_toggle": "Bật nhạc nền",
        "sidebar_info": "💡 Không gian chữa lành không áp lực dành riêng cho bạn!",
        "home_title": "🌿 Chào mừng đến với không gian xanh của bạn",
        "home_desc": "Đây là vùng đất mà người ấy trao cho bạn. Nơi đây không có áp lực hay tạp âm phiền muộn, chỉ có không gian, tâm trạng vui vẻ và sự đồng hành ấm áp của riêng bạn!",
        "quote_title": "✨ Người ấy nói với bạn",
        "quote_text": "“Dù đối mặt với khó khăn hiện tại hay biển sao trong tương lai, hãy cứ từ từ, theo nhịp điệu của riêng bạn. Bạn luôn rất tuyệt vời và tài năng.”",
        "timer_title": "⏳ Thời gian người ấy thức dậy còn...",
        "timer_unit_d": "ngày", "timer_unit_h": "giờ", "timer_unit_m": "phút",
        "timer_footer": "Hãy cùng mong chờ khoảng thời gian mùa đông ấm áp sắp tới nhé!",
        "flower_title": "🌸 Ngôn ngữ hoa & Lời chúc",
        "flower_desc": "Nơi đây tràn ngập những loài hoa ý nghĩa. Hãy chọn một loại cây mang ý nghĩa tốt đẹp để mang lại may mắn cho ngày mới!",
        "flower_btn": "🎲 Rút hoa hôm nay", "flower_result": "Bạn đã rút được: ", "flower_lang": "✨ Ý nghĩa hoa", "flower_fortune": "Vận may", "flower_msg": "Lời chúc độc quyền",
        "xmas_title": "🎄 Giáng Sinh Đặc Biệt BONUS",
        "xmas_desc": "Chào mừng bạn đến với khu rừng tuyết mùa đông! Nhấp vào nút bên dưới để thắp sáng cây thông Noel và nhận lời chúc từ ông già Noel.",
        "xmas_btn": "🌟 Thắp sáng điều ước Giáng Sinh",
        "xmas_box_title": "🎁 Thông báo từ Ông Già Noel",
        "xmas_box_text": "“Ho ho ho ho! Chính cháu đã đánh thức ta phải không! Mong rằng khu rừng xanh và những điều kỳ diệu này sẽ sưởi ấm trái tim cháu trong mùa đông này. Ho ho ho ho! Dù cháu muốn một cuộc sống bình yên hay những chuyến phiêu lưu trong tương lai, ông già Noel sẽ luôn ủng hộ cháu hết mình! Merry Christmas & Happy Every Day My child! 🌲❄️✨”",
        "xmas_placeholder": "👆 Nhấp vào nút phía trên để đánh thức bông tuyết và người ấy nhé!"
    },
    "Bahasa Indonesia": {
        "nav_title": "🌿 Menu Navigasi", "nav_select": "Pilih ruang nyaman:",
        "menu_1": "🏠 Hutan Hijau & Hitung Mundur", "menu_2": "🌸 Makna Bunga & Pesan Harapan", "menu_3": "🎄 Spesial Natal",
        "music_title": "🎵 Pemutar Musik Relaksasi", "music_toggle": "Nyalakan Musik Latar",
        "sidebar_info": "💡 Ruang pemulihan bebas stres khusus untukmu!",
        "home_title": "🌿 Selamat Datang di Surga Hijau Eksklusifmu",
        "home_desc": "Ini adalah wilayah yang diberikan oleh orang itu untukmu. Di sini tidak ada tekanan atau kebisingan—hanya ruangmu sendiri, suasana hati yang baik, dan kehangatan!",
        "quote_title": "✨ Kata Orang Itu Kepadamu",
        "quote_text": "\"Baik saat menghadapi kesulitan saat ini maupun lautan bintang di masa depan, perlahan saja dan ikuti ritmemu sendiri. Kamu selalu hebat dan sangat berbakat.\"",
        "timer_title": "⏳ Waktu hingga orang spesial itu terbangun...",
        "timer_unit_d": "hari", "timer_unit_h": "jam", "timer_unit_m": "menit",
        "timer_footer": "Mari kita nantikan waktu musim dingin yang hangat bersama!",
        "flower_title": "🌸 Makna Bunga & Pesan Harapan",
        "flower_desc": "Penuh dengan bunga bermakna mendalam. Pilih tanaman dengan berkah indah untuk membawa keberuntungan besar hari ini!",
        "flower_btn": "🎲 Ambil Bunga Hari Ini", "flower_result": "Kamu mendapatkan: ", "flower_lang": "✨ Arti Bunga", "flower_fortune": "Keberuntungan", "flower_msg": "Pesan Berkat Eksklusif",
        "xmas_title": "🎄 BONUS Spesial Natal",
        "xmas_desc": "Selamat datang di hutan salju musim dingin! Klik tombol di bawah untuk menyalakan pohon Natal dan berkah dari Sinterklas.",
        "xmas_btn": "🌟 Nyalakan Harapan Natal",
        "xmas_box_title": "🎁 Pesan dari Sinterklas",
        "xmas_box_text": "\"Ho ho ho ho! Kamu yang membangunkanku, ya! Semoga hutan hijau eksklusif ini memberimu kehangatan di musim dingin. Ho ho ho ho! Baik kamu ingin hidup tenang atau berpetualang di masa depan, Sinterklas akan selalu mendukungmu penuh! Merry Christmas & Happy Every Day My child! 🌲❄️✨\"",
        "xmas_placeholder": "👆 Klik tombol di atas untuk membangunkan salju dan orang spesial itu!"
    },
    "ไทย": {
        "nav_title": "🌿 เมนูนำทาง", "nav_select": "เลือกพื้นที่อบอุ่นของคุณ:",
        "menu_1": "🏠 ป่าสีเขียวและการนับถอยหลัง", "menu_2": "🌸 ความหมายของดอกไม้และคำทำนาย", "menu_3": "🎄 โบนัสพิเศษคริสต์มาส",
        "music_title": "🎵 เครื่องเล่นเพลงบำบัด", "music_toggle": "เปิดเพลงพื้นหลัง",
        "sidebar_info": "💡 พื้นที่พักผ่อนไร้ความเครียดสำหรับคุณ คอยให้กำลังใจเสมอ!",
        "home_title": "🌿 ยินดีต้อนรับสู่ดินแดนสีเขียวส่วนตัวของคุณ",
        "home_desc": "นี่คือดินแดนที่คนสำคัญมอบให้คุณ ที่นี่ไม่มีความกดดันหรือเสียงรบกวน มีเพียงพื้นที่ของคุณ อารมณ์ดีๆ และความอบอุ่น รอคอยการปรากฏตัวของเขาคนนั้น!",
        "quote_title": "✨ ข้อความถึงคุณ",
        "quote_text": "\"ไม่ว่าจะเผชิญกับความยากลำบากหรืออนาคตที่กว้างไกล ค่อยๆ ก้าวไปตามจังหวะของคุณเอง คุณเก่งและมีความสามารถเสมอ\"",
        "timer_title": "⏳ เวลาจนกว่าคนสำคัญจะตื่นขึ้น...",
        "timer_unit_d": "วัน", "timer_unit_h": "ชม.", "timer_unit_m": "นาที",
        "timer_footer": "มาตั้งตารอช่วงเวลาฤดูหนาวที่อบอุ่นด้วยกันเถอะ!",
        "flower_title": "🌸 ความหมายของดอกไม้และคำทำนาย",
        "flower_desc": "สถานที่เต็มไปด้วยดอกไม้ที่มีความหมาย เลือกพืชพรรณที่มีความหมายดีๆ เพื่อนำพาโชค 1 วันเต็มมาให้คุณ!",
        "flower_btn": "🎲 สุ่มดอกไม้ประจำวัน", "flower_result": "คุณได้ดอก: ", "flower_lang": "✨ ความหมาย", "flower_fortune": "โชคลาภ", "flower_msg": "คำอวยพรพิเศษ",
        "xmas_title": "🎄 โบนัสพิเศษคริสต์มาส",
        "xmas_desc": "ยินดีต้อนรับสู่ป่าหิมะฤดูหนาว! คลิกปุ่มด้านล่างเพื่อเปิดไฟต้นคริสต์มาสและรับคำอวยพรจากซานตาคลอส",
        "xmas_btn": "🌟 จุดประกายความปรารถนาคริสต์มาส",
        "xmas_box_title": "🎁 ประกาศจากซานตาคลอส",
        "xmas_box_text": "\"โฮ โฮ โฮ โฮ! เธอปลุกฉันสินะ! หวังว่าป่าสีเขียวแห่งนี้จะนำความอบอุ่นมาให้เธอในฤดูหนาวนี้นะ ไม่ว่าจะอยากใช้ชีวิตสงบๆ หรือผจญภัยในอนาคต ซานตาคลอสจะคอยสนับสนุนเธอเต็มที่แน่นอน! Merry Christmas & Happy Every Day My child！ 🌲❄️✨\"",
        "xmas_placeholder": "👆 คลิกปุ่มด้านข้างเพื่อปลุกเกล็ดหิมะและคนสำคัญคนนั้น!"
    }
}

# ==================== 側邊欄導覽與語言選擇 ====================
selected_lang = st.sidebar.selectbox("🌍 選擇語言 / Language", list(translations.keys()), index=0)
t = translations[selected_lang]

st.sidebar.markdown(f"## {t['nav_title']}")
menu = st.sidebar.radio(
    t["nav_select"],
    [t["menu_1"], t["menu_2"], t["menu_3"]]
)

st.sidebar.markdown("---")
st.sidebar.markdown(f"### {t['music_title']}")
bgm_toggle = st.sidebar.toggle(t["music_toggle"], value=False)

st.sidebar.markdown("---")
st.sidebar.info(t["sidebar_info"])

# ==================== 原生穩定音樂播放控制 ====================
if bgm_toggle:
    is_xmas_active = (menu == t["menu_3"] and st.session_state.show_tree_bg)
    
    if not is_xmas_active:
        if happy_audio_base64:
            st.markdown(f"""
                <audio autoplay loop controls style="display:none;">
                    <source src="data:audio/mp3;base64,{happy_audio_base64}" type="audio/mp3">
                </audio>
            """, unsafe_allow_html=True)
    else:
        if xmas_audio_base64:
            st.markdown(f"""
                <audio autoplay loop controls style="display:none;">
                    <source src="data:audio/mp3;base64,{xmas_audio_base64}" type="audio/mp3">
                </audio>
            """, unsafe_allow_html=True)

# ==================== 1. 首頁：綠意森林與倒數 ====================
if menu == t["menu_1"]:
    st.markdown(f"""
        <style>
        .stApp {{
            background: linear-gradient(rgba(0, 0, 0, 0.2), rgba(0, 0, 0, 0.2)), 
                        url("data:image/jpeg;base64,{green_bg_base64}");
            background-size: cover;
            background-position: center bottom;
            background-attachment: fixed;
        }}
        </style>
    """, unsafe_allow_html=True)

    st.markdown(f"<h1 class='title-text'>{t['home_title']}</h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='color: #fff; font-size: 1.05rem; font-weight: 600; text-shadow: 0 2px 4px rgba(0,0,0,0.9);'>{t['home_desc']}</p>", unsafe_allow_html=True)
    
    st.markdown(f"""
        <div class='card'>
            <h3 style='color: #2e5a44; margin-top: 0;'>{t['quote_title']}</h3>
            <p style='font-size: 1.1rem; color: #2d3748; line-height: 1.6;'>
            {t['quote_text']}
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    taipei_tz = datetime.timezone(datetime.timedelta(hours=8))
    now = datetime.datetime.now(taipei_tz)
    christmas = datetime.datetime(now.year, 12, 25, 0, 0, 0, tzinfo=taipei_tz)
    if now > christmas:
        christmas = datetime.datetime(now.year + 1, 12, 25, 0, 0, 0, tzinfo=taipei_tz)
    delta = christmas - now
    days = delta.days
    hours = delta.seconds // 3600
    minutes = (delta.seconds % 3600) // 60

    st.markdown(f"""
        <div class='card' style='background: rgba(230, 242, 236, 0.96); text-align: center;'>
            <h3 style='color: #2e5a44; margin-top: 0;'>{t['timer_title']}</h3>
            <div class="timer-box">
                <h2 style='color: #1e3d2f; margin: 0; font-size: 1.8rem;'>🎁 {days} {t['timer_unit_d']} {hours} {t['timer_unit_h']} {minutes} {t['timer_unit_m']} 🎄</h2>
            </div>
            <p style='color: #355843; font-weight: 650; margin-top: 10px;'>{t['timer_footer']}</p>
        </div>
    """, unsafe_allow_html=True)

# ==================== 2. 吉祥花語與解憂籤詩 ====================
elif menu == t["menu_2"]:
    st.markdown(f"""
        <style>
        .stApp {{
            background: linear-gradient(rgba(0, 0, 0, 0.2), rgba(0, 0, 0, 0.2)), 
                        url("data:image/jpeg;base64,{green_bg_base64}");
            background-size: cover;
            background-position: center bottom;
            background-attachment: fixed;
        }}
        </style>
    """, unsafe_allow_html=True)

    st.markdown(f"<h1 class='title-text'>{t['flower_title']}</h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='color: #fff; font-size: 1.05rem; font-weight: 600; text-shadow: 0 2px 4px rgba(0,0,0,0.9);'>{t['flower_desc']}</p>", unsafe_allow_html=True)

    lucky_plants = [
        {"plant": "🌸 蝴蝶蘭", "flower_language": "幸福向你靠近、高潔典雅、事事順心", "fortune": "大吉", "msg": "蝴蝶蘭象徵幸福到來與好運連連。今天的你散發著獨特而高雅的魅力，自信往前走，機會就在轉角！"},
        {"plant": "🌻 向日葵", "flower_language": "信念、光輝、勇敢追夢、充滿朝氣", "fortune": "超吉", "msg": "永遠朝向陽光生長的向日葵！不管外在環境如何，你內心始終有一股溫暖而堅定的力量，勇敢去發光吧。"},
        {"plant": "🌿 桂花", "flower_language": "崇高、吉祥、迎風飄香、貴人相助", "fortune": "吉上加吉", "msg": "桂花開口，清香自來。這陣子你的努力與才華會像桂花香一樣悄悄傳開，遇到欣賞你的溫暖貴人！"},
        {"plant": "🌷 鬱金香", "flower_language": "永恆的祝福、慈愛、名譽與美滿", "fortune": "大發", "msg": "典雅的鬱金香代表著美好的成果。你過去在景觀設計上的累積與美感，都是無價的寶藏，靜待花開即可。"},
        {"plant": "🍀 四葉幸運草", "flower_language": "幸運、希望、真愛與健康", "fortune": "平安喜樂", "msg": "尋獲四葉草需要一點緣分，正如美好的契合。今天的你被幸運溫柔包圍，放鬆心情，一切都會順心如意！"},
        {"plant": "🌿 虎尾蘭", "flower_language": "堅韌不拔、強大保護力、步步高升", "fortune": "穩健大吉", "msg": "具有強大淨化與適應力的虎尾蘭。你擁有面對挑戰時的過人韌性，一步一腳印，絕對能達成心中的理想目標。"},
        {"plant": "🌺 繡球花", "flower_language": "希望、團聚、美滿、永恆的幸福", "fortune": "福氣滿滿", "msg": "繡球花圓滿的花型象徵著圓滿與好人緣。今天適合展現親和力，周遭的溫暖會回饋到你身上！"},
        {"plant": "🌹 茶花", "flower_language": "可愛、謙遜、理想的愛、謹慎而堅定", "fortune": "事事如意", "msg": "茶花在寒冬中依然綻放。這代表著你內心擁有非常扎實的底蘊與實力，冷靜應對，絕對能驚豔全場。"},
        {"plant": "🌿 琴葉榕", "flower_language": "和平、長久、高大挺拔、清新文藝", "fortune": "大吉大利", "msg": "姿態優雅大方的琴葉榕，能為空間帶來安定的氣場。今天適合靜心規劃未來，每一步都在往好的方向前進。"},
        {"plant": "🌾 薰衣草", "flower_language": "等待愛情、心想事成、寧靜與療癒", "fortune": "心曠神怡", "msg": "帶著浪漫香氣的薰衣草，為你洗去內心的疲憊。給自己一杯茶的時間放空，好靈感隨之而來。"},
        {"plant": "🌼 雛菊", "flower_language": "純潔、天真、和平、希望與暗戀的幸福", "fortune": "喜事連連", "msg": "像小太陽一樣樸實而溫暖的雛菊。保持赤子之心與對未來的熱情，簡單的小確幸今天就會找上門！"},
        {"plant": "🎋 翠竹", "flower_language": "正直、高風亮節、節節高升、平安吉祥", "fortune": "步步高升", "msg": "竹子虛心有節、韌性極強。面對任何挑戰你總能迎刃而解，未來的每一步都會穩扎穩打、節節高升！"}
    ]

    if st.button(t["flower_btn"]):
        picked = random.choice(lucky_plants)
        st.markdown(f"""
            <div class='card' style='border-left: 6px solid #2e5a44;'>
                <h3 style='color: #2e5a44; margin-top: 0;'>🌿 {t['flower_result']}{picked['plant']}</h3>
                <p style='color: #2d3748;'><strong>{t['flower_lang']}</strong>：<span style='color: #b7791f; font-weight: bold;'>{picked['flower_language']}</span>（{t['flower_fortune']}：{picked['fortune']}）</p>
                <hr style='border: none; border-top: 1px solid #e2e8f0; margin: 12px 0;'>
                <p style='color: #2d3748; line-height: 1.6;'>💬 <strong>{t['flower_msg']}</strong>：{picked['msg']}</p>
            </div>
        """, unsafe_allow_html=True)

# ==================== 3. 聖誕限定彩蛋專區 (已解鎖版本 + 自動切換聖誕音樂) ====================
elif menu == t["menu_3"]:
    current_bg = xmas_tree_bg_base64 if st.session_state.show_tree_bg and xmas_tree_bg_base64 else xmas_bg_base64
    bg_mime = "image/jpeg" if st.session_state.show_tree_bg else "image/png"

    st.markdown(f"""
        <style>
        .stApp {{
            background: linear-gradient(rgba(0, 0, 0, 0.3), rgba(0, 0, 0, 0.3)), 
                        url("data:{bg_mime};base64,{current_bg}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        .christmas-title {{
            color: #f6e05e !important;
            text-shadow: 0 2px 6px rgba(0,0,0,0.9);
        }}
        .christmas-desc {{
            color: #edf2f7 !important;
            text-shadow: 0 1px 4px rgba(0,0,0,0.9);
            font-size: 1.05rem;
        }}
        </style>
    """, unsafe_allow_html=True)

    st.markdown(f"<h1 class='title-text christmas-title'>{t['xmas_title']}</h1>", unsafe_allow_html=True)
    st.markdown(f"<p class='christmas-desc'>{t['xmas_desc']}</p>", unsafe_allow_html=True)

    # 點擊按鈕後會直接解鎖背景、掉落雪花，並且音樂會自動無縫切換為 bgm_xmas
    if st.button(t["xmas_btn"]):
        st.session_state.show_tree_bg = True
        st.rerun()

    if st.session_state.show_tree_bg:
        st.snow()
        st.markdown(f"""
            <div class='christmas-card'>
                <h3 style='color: #f6e05e; margin-top: 0;'>{t['xmas_box_title']}</h3>
                <p style='font-size: 1.1rem; color: #fff; font-weight: 500; line-height: 1.7;'>
                {t['xmas_box_text']}
                </p>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
            <div style='padding: 25px; background: rgba(15, 23, 42, 0.85); border-radius: 16px; text-align: center; border: 2px dashed #f6e05e; backdrop-filter: blur(8px);'>
                <p style='color: #f6e05e; margin: 0; font-weight: 600; text-shadow: 0 1px 2px rgba(0,0,0,0.8);'>{t['xmas_placeholder']}</p>
            </div>
        """, unsafe_allow_html=True)
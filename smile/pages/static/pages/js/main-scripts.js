/**
 * ========================================
 * Main Scripts JS
 * ========================================
 * Version: 1.2 - แก้ปัญหา YouTube Player ไม่แสดง
 * ========================================
 */

// ========================================
// Global Variables
// ========================================
let player;
let musicWasPausedByVideo = false;
let originalVolume = 0.5;
let volumeResumeTimeout;
let audio;

// ⭐ รอให้ DOM โหลดเสร็จก่อน
document.addEventListener('DOMContentLoaded', function() {
    console.log('🌐 DOM Content Loaded');
    
    audio = document.getElementById('bgMusic');
    
    // ⭐ ตรวจสอบว่ามี youtubeVideo element หรือไม่
    const youtubeContainer = document.getElementById('youtubeVideo');
    console.log('🔍 YouTube Container:', youtubeContainer);
    
    if (!youtubeContainer) {
        console.error('❌ ไม่พบ element #youtubeVideo ใน middle.html!');
        console.error('   กรุณาตรวจสอบว่า middle.html มี <div id="youtubeVideo"></div>');
    } else {
        console.log('✅ พบ YouTube Container แล้ว');
    }
    
    // ตั้งค่า volume เริ่มต้น
    if (audio) {
        audio.volume = 0.5;
        originalVolume = 0.5;
        console.log('✅ ตั้งค่า audio volume เรียบร้อย');
    }
});


// ========================================
// YouTube API Ready - สร้าง Player
// ⭐ ต้องเป็น global function เพื่อให้ YouTube API เรียกได้
// ========================================
window.onYouTubeIframeAPIReady = function() {
    console.log('✅ YouTube IFrame API is ready, creating player...');
    
    // ⭐ ตรวจสอบอีกครั้งก่อนสร้าง Player
    const youtubeContainer = document.getElementById('youtubeVideo');
    if (!youtubeContainer) {
        console.error('❌ ไม่สามารถสร้าง YouTube Player ได้ - ไม่พบ #youtubeVideo');
        return;
    }
    
    console.log('📺 กำลังสร้าง YouTube Player...');
    
    try {
        player = new YT.Player('youtubeVideo', {
            height: '100%',
            width: '100%',
            videoId: 'cIJQrqAHpZI',
            playerVars: {
                'rel': 0,
                'modestbranding': 1,
                'fs': 1,
                'enablejsapi': 1,
                'vq': 'hd1080',
                'hd': 1,
                'quality': 'highres'
            },
            events: {
                'onReady': onPlayerReady,
                'onStateChange': onPlayerStateChange,
                'onError': onPlayerError
            }
        });
        console.log('✅ YouTube Player สร้างสำเร็จ!');
    } catch (error) {
        console.error('❌ เกิดข้อผิดพลาดในการสร้าง Player:', error);
    }
};


// ========================================
// Player Error Handler - เพิ่มใหม่
// ========================================
function onPlayerError(event) {
    console.error('❌ YouTube Player Error:', event.data);
    
    const errorMessages = {
        2: 'Video ID ไม่ถูกต้อง',
        5: 'HTML5 Player Error',
        100: 'ไม่พบวิดีโอ หรือถูกลบแล้ว',
        101: 'เจ้าของวิดีโอไม่อนุญาตให้เล่นแบบ embedded',
        150: 'เจ้าของวิดีโอไม่อนุญาตให้เล่นแบบ embedded'
    };
    
    const errorMsg = errorMessages[event.data] || 'ข้อผิดพลาดไม่ทราบสาเหตุ';
    console.error(`   สาเหตุ: ${errorMsg}`);
    alert(`❌ ไม่สามารถโหลดวิดีโอได้\n\nรหัสข้อผิดพลาด: ${event.data}\nสาเหตุ: ${errorMsg}`);
}


// ========================================
// Player Ready - Setup Event Listeners
// ========================================
function onPlayerReady(event) {
    console.log('✅ YouTube Player is ready');
    console.log('🎮 Player Object:', player);
    
    // ⭐ ตรวจสอบว่า Player แสดงผลหรือไม่
    const iframe = document.querySelector('#youtubeVideo iframe');
    if (iframe) {
        console.log('✅ YouTube iframe ถูกสร้างแล้ว');
        console.log('   Size:', iframe.offsetWidth, 'x', iframe.offsetHeight);
    } else {
        console.warn('⚠️ ไม่พบ YouTube iframe!');
    }
    
    setupVideoCardListeners();
}


// ========================================
// Setup Video Card Click Listeners (with Debug)
// ========================================
function setupVideoCardListeners() {
    const videoCards = document.querySelectorAll('.video-card');
    console.log('🔍 Setting up video card listeners, found:', videoCards.length, 'cards');

    // แสดง URL ทั้งหมดที่พบ
    videoCards.forEach((card, index) => {
        const url = card.getAttribute('data-video-url');
        console.log(`  Card ${index + 1}: ${url}`);
    });

    if (videoCards.length === 0) {
        console.error('❌ ไม่พบ .video-card เลย! ตรวจสอบว่า right_Box.html โหลดแล้วหรือยัง');

        // ลอง setup อีกครั้งหลัง 2 วินาที
        setTimeout(() => {
            console.log('🔄 พยายาม setup video cards อีกครั้ง...');
            setupVideoCardListeners();
        }, 2000);
        return;
    }

    videoCards.forEach((card, index) => {
        card.style.cursor = 'pointer';

        card.addEventListener('click', function (e) {
            e.preventDefault();
            e.stopPropagation();

            console.log('='.repeat(50));
            console.log('🎬 คลิกการ์ดที่:', index + 1);
            console.log('📋 Title:', this.getAttribute('data-title'));

            // ลองดึง URL ก่อน
            let videoUrl = this.getAttribute('data-video-url') || this.dataset.videoUrl || '';
            console.log('📎 Video URL:', videoUrl);

            // ถ้าไม่มี URL ลองดึง Video ID โดยตรง
            let videoId = null;

            if (videoUrl && videoUrl.trim() !== '') {
                videoId = getYouTubeVideoId(videoUrl);
                console.log('📹 Video ID (from URL):', videoId);
            } else {
                // ลอง fallback ไปที่ data-video-id
                videoId = this.getAttribute('data-video-id') || this.dataset.videoId || '';
                console.log('📹 Video ID (direct):', videoId);
            }

            if (!videoId || videoId.trim() === '') {
                console.error('❌ ไม่พบ Video ID');
                console.error('   URL:', videoUrl);
                console.error('   Video ID:', videoId);
                alert('❌ ไม่พบ Video ID\n\nURL: ' + videoUrl + '\nVideo ID: ' + videoId);
                return;
            }

            console.log('🎮 Player:', player);
            console.log('🔧 Player.loadVideoById:', player ? player.loadVideoById : 'undefined');

            if (player && player.loadVideoById) {
                console.log('✅ กำลังโหลดวิดีโอ:', videoId);

                try {
                    player.loadVideoById({
                        videoId: videoId,
                        startSeconds: 0
                    });
                    console.log('✅ โหลดวิดีโอสำเร็จ!');

                    // Scroll ไปที่ YouTube Player
                    const centerElement = document.querySelector('.center');
                    if (centerElement) {
                        console.log('📜 Scrolling to center...');
                        centerElement.scrollIntoView({ behavior: 'smooth', block: 'center' });
                    } else {
                        console.warn('⚠️ ไม่พบ .center element');
                    }
                } catch (error) {
                    console.error('❌ Error loading video:', error);
                    alert('❌ เกิดข้อผิดพลาด: ' + error.message);
                }
            } else {
                console.error('❌ YouTube Player ยังไม่พร้อม');
                console.error('   Player:', player);
                console.error('   loadVideoById:', player ? player.loadVideoById : 'undefined');
                alert('❌ YouTube Player ยังไม่พร้อม กรุณารอสักครู่...');
            }

            console.log('='.repeat(50));
        });
    });

    console.log('✅ Setup video card listeners เสร็จสิ้น');
}


// ========================================
// Player State Change - ควบคุมเพลงพื้นหลัง
// ========================================
function onPlayerStateChange(event) {
    const muteBtn = document.getElementById('muteBtn');
    const volumeSlider = document.getElementById('volumeSlider');
    const volumeLevel = document.getElementById('volumeLevel');

    if (event.data === YT.PlayerState.ENDED) {
        console.log('⏹️ Video ended, stopping at first frame');
        player.seekTo(0);
        player.pauseVideo();

        console.log('⏳ Waiting 30 seconds before resuming background music...');
        clearTimeout(volumeResumeTimeout);
        volumeResumeTimeout = setTimeout(() => {
            console.log('🎵 Resuming background music after 30 seconds');
            if (audio) {
                audio.volume = originalVolume;
            }
            if (volumeSlider) volumeSlider.value = originalVolume * 100;
            if (volumeLevel) volumeLevel.textContent = Math.round(originalVolume * 100) + '%';

            if (muteBtn) {
                if (originalVolume < 0.3) {
                    muteBtn.textContent = '🔈';
                } else if (originalVolume < 0.7) {
                    muteBtn.textContent = '🔉';
                } else {
                    muteBtn.textContent = '🔊';
                }
            }

            musicWasPausedByVideo = false;
        }, 30000);
    }
    else if (event.data === YT.PlayerState.PLAYING) {
        console.log('▶️ Video is playing, setting background music volume to 0');

        clearTimeout(volumeResumeTimeout);

        if (audio && audio.volume > 0) {
            originalVolume = audio.volume;
        }

        if (audio) audio.volume = 0;
        if (volumeSlider) volumeSlider.value = 0;
        if (volumeLevel) volumeLevel.textContent = '0%';
        if (muteBtn) muteBtn.textContent = '🔇';
        musicWasPausedByVideo = true;
    }
    else if (event.data === YT.PlayerState.PAUSED) {
        console.log('⏸️ Video paused, waiting 30 seconds before resuming background music...');

        clearTimeout(volumeResumeTimeout);
        volumeResumeTimeout = setTimeout(() => {
            console.log('🎵 Resuming background music after 30 seconds of pause');
            if (audio) {
                audio.volume = originalVolume;
            }
            if (volumeSlider) volumeSlider.value = originalVolume * 100;
            if (volumeLevel) volumeLevel.textContent = Math.round(originalVolume * 100) + '%';

            if (muteBtn) {
                if (originalVolume < 0.3) {
                    muteBtn.textContent = '🔈';
                } else if (originalVolume < 0.7) {
                    muteBtn.textContent = '🔉';
                } else {
                    muteBtn.textContent = '🔊';
                }
            }

            musicWasPausedByVideo = false;
        }, 30000);
    }
}


// ========================================
// Extract YouTube Video ID from URL
// ========================================
function getYouTubeVideoId(url) {
    console.log('🔍 กำลังแยก Video ID จาก:', url);

    const patterns = [
        /(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\?\/]+)/,
        /^([a-zA-Z0-9_-]{11})$/
    ];

    for (let pattern of patterns) {
        const match = url.match(pattern);
        if (match && match[1]) {
            console.log('✅ พบ Video ID:', match[1]);
            return match[1];
        }
    }

    console.error('❌ ไม่พบ Video ID ใน URL:', url);
    return null;
}


// ========================================
// Auto-play Background Music
// ========================================
document.addEventListener('click', function () {
    if (audio && audio.paused && !musicWasPausedByVideo) {
        audio.play().catch(e => console.log('Auto-play prevented:', e));
    }
}, { once: true });


// ========================================
// Window Load Event
// ========================================
window.addEventListener('load', function () {
    console.log('🌐 หน้าเว็บโหลดเสร็จแล้ว');

    if (audio) {
        audio.play().catch(e => {
            console.log('Auto-play prevented. Click anywhere to start music.');
        });
    }

    setTimeout(function () {
        if (typeof YT !== 'undefined' && YT.Player && !player) {
            console.log('⚠️ YouTube API already loaded, initializing player manually...');
            window.onYouTubeIframeAPIReady();
        } else if (!player) {
            console.log('⏳ Waiting for YouTube API...');
        } else {
            console.log('✅ Player already initialized');
        }
    }, 500);

    loadYouTubeComments('cIJQrqAHpZI');
});


// ========================================
// Load YouTube Comments
// ========================================
async function loadYouTubeComments(videoId) {
    const commentsList = document.querySelector('.comments-list');
    const commentsCount = document.querySelector('.comments-count');

    if (!commentsList) {
        console.log('Comments list element not found');
        return;
    }

    commentsList.innerHTML = '<div class="comments-loading">⏳ กำลังโหลดความคิดเห็น...</div>';

    try {
        const response = await fetch(`/api/youtube-comments/?video_id=${videoId}`);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.message || 'Failed to load comments');
        }

        if (!data.success || !data.comments || data.comments.length === 0) {
            commentsList.innerHTML = '<div class="comments-loading">ไม่พบความคิดเห็น</div>';
            return;
        }

        if (commentsCount) {
            commentsCount.textContent = `(${data.total_comments || data.comments.length})`;
        }

        const commentsHTML = data.comments.map((comment) => {
            return `
                <div class="comment-item">
                    <div class="comment-header">
                        <div class="comment-avatar">
                            <img src="${comment.author_profile_image}" alt="${comment.author}" loading="lazy">
                        </div>
                        <div class="comment-author-info">
                            <p class="comment-author">${comment.author}</p>
                            <span class="comment-time">${comment.time_ago}</span>
                        </div>
                    </div>
                    <p class="comment-text">${comment.text}</p>
                    <div class="comment-actions">
                        <span class="comment-likes">👍 ${comment.likes}</span>
                        <span>ตอบกลับ</span>
                    </div>
                </div>
            `;
        }).join('');

        commentsList.innerHTML = commentsHTML;
        console.log('✅ Loaded', data.comments.length, 'comments from YouTube API');

    } catch (error) {
        console.error('❌ Error loading comments:', error);
        commentsList.innerHTML = `
            <div class="comments-loading" style="color: rgba(255, 100, 100, 0.8);">
                ⚠️ ไม่สามารถโหลดความคิดเห็นได้<br>
                <small style="font-size: 12px; margin-top: 10px; display: block;">
                    ${error.message || 'กรุณาตรวจสอบ YouTube API Key ใน settings.py'}
                </small>
            </div>
        `;
    }
}
# Mobile Bottom Sheet - Restore Instructions

## วันที่: 2025-10-16

## การเปลี่ยนแปลง

ได้ทำการปรับปรุง Mobile UX ของเว็บไซต์โดยเปลี่ยนจาก Comments Section แบบเดิม (ใช้พื้นที่คงที่) เป็น **Bottom Sheet** แบบ Mobile-Native

### ไฟล์ที่แก้ไข

**ไฟล์หลัก:**
- `smile/pages/templates/black.html`

**ไฟล์ Backup:**
- `smile/pages/templates/black.html.backup` (สำรองไว้ก่อนแก้ไข)

---

## การเปลี่ยนแปลงที่สำคัญ

### 1. CSS (Mobile @media max-width: 640px)

**Lines 512-707** - เพิ่ม Bottom Sheet CSS:

```css
/* 📱 Mobile Bottom Sheet สำหรับ Comments */
.left {
    position: fixed;
    bottom: -450px; /* ซ่อนใต้หน้าจอ */
    height: 500px;
    z-index: 1001;
    transition: bottom 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

.left.show {
    bottom: 0; /* เลื่อนขึ้นมาแสดง */
}

/* Toggle Button */
.comments-toggle-btn {
    display: flex;
    position: fixed;
    bottom: 80px;
    right: 15px;
    z-index: 1000;
}

/* Overlay */
.comments-overlay {
    background: rgba(0, 0, 0, 0.5);
    z-index: 1000;
}
```

**การปรับ Logo สำหรับ Mobile:**
- ลดขนาดจาก 95px → 60px
- ปรับตำแหน่งให้เหมาะกับหน้าจอเล็ก

### 2. HTML Elements

**Lines 1352-1357** - เพิ่ม Toggle Button และ Overlay:

```html
<!-- 💬 Mobile: ปุ่มเปิด/ปิด Comments และ Overlay -->
<button class="comments-toggle-btn" onclick="toggleComments()">
    💬 ความคิดเห็น
    <span class="comments-badge" id="commentsBadge">43</span>
</button>
<div class="comments-overlay" onclick="closeComments()"></div>
```

### 3. JavaScript Functions

**Lines 1703-1764** - เพิ่ม Bottom Sheet Functions:

```javascript
// 💬 Bottom Sheet Functions for Mobile Comments
function toggleComments() { ... }
function closeComments() { ... }

// 📱 Swipe Down to Close (Mobile Touch Gesture)
// - รองรับการปัดลง (swipe down) มากกว่า 100px เพื่อปิด
```

---

## วิธีกู้คืนกลับเป็นเวอร์ชันเดิม

### Option 1: ใช้ไฟล์ Backup (แนะนำ)

```bash
# บนเครื่อง Local
cd D:\GitHub\website-cmm-django\smile\pages\templates

# คัดลอกไฟล์ backup กลับมาแทนที่
cp black.html.backup black.html

# Upload ไปยัง Production Server
cat black.html | ssh root@147.50.228.51 "cat > /root/app/website-cmm-django/smile/pages/templates/black.html"

# Restart Web Service
ssh root@147.50.228.51 "cd /root/app/website-cmm-django && docker compose -f docker-compose.prod.yml restart web"
```

### Option 2: ใช้ Git Revert (ถ้า commit แล้ว)

```bash
# ดูประวัติ commit
git log --oneline -10

# Revert commit ที่เกี่ยวข้อง
git revert <commit-hash>

# Push กลับไป
git push origin dev-website-v.1
```

### Option 3: Manual Rollback (ถ้า backup หาย)

**ลบส่วนที่เพิ่มเข้าไป:**

1. **ลบ Mobile CSS** (lines 512-707):
   - ลบทั้งหมดที่เกี่ยวกับ `.comments-toggle-btn`, `.comments-overlay`, และ Bottom Sheet styles

2. **ลบ HTML Elements** (lines 1352-1357):
   - ลบ `<button class="comments-toggle-btn">`
   - ลบ `<div class="comments-overlay">`

3. **ลบ JavaScript Functions** (lines 1703-1764):
   - ลบ `toggleComments()`
   - ลบ `closeComments()`
   - ลบ swipe gesture handlers

4. **คืนค่า CSS เดิมสำหรับ Mobile** (@media max-width: 640px):

```css
.left {
    width: 100%;
    height: 300px;
    margin: 0;
}

.logo-container img {
    height: 95px; /* คืนค่าเดิม */
}
```

---

## การทดสอบหลังกู้คืน

1. **ทดสอบบน Desktop:**
   - เปิด https://cmm-universal.com
   - ตรวจสอบว่า Comments แสดงทางซ้ายปกติ

2. **ทดสอบบน Mobile:**
   - เปิดด้วย DevTools (400x824px)
   - ตรวจสอบว่า Comments แสดงแบบเดิม (ไม่มี Bottom Sheet)
   - Logo กลับมาขนาดปกติ

---

## ข้อมูลติดต่อ

- **Branch:** dev-website-v.1
- **Production Server:** 147.50.228.51
- **Backup File Location:** `D:\GitHub\website-cmm-django\smile\pages\templates\black.html.backup`
- **Modified By:** Claude Code
- **Date:** 2025-10-16

---

## Features ที่เพิ่มเข้ามา

✅ **Bottom Sheet UI Pattern** - Modern mobile-native design
✅ **Smooth Animations** - cubic-bezier transitions (0.4s)
✅ **Swipe Gesture Support** - Swipe down >100px to close
✅ **Click Outside to Close** - Overlay dismissal
✅ **Body Scroll Lock** - Prevent scrolling when sheet is open
✅ **Auto Badge Update** - Sync comment count from YouTube API
✅ **Responsive Logo** - 60px on mobile (down from 95px)
✅ **Better Touch Targets** - Minimum 60px height for mobile
✅ **Improved Spacing** - More content visible on small screens

---

## หมายเหตุ

การเปลี่ยนแปลงนี้ไม่กระทบ:
- Desktop layout (1024px+)
- Tablet layout (640px - 1024px)
- ฟังก์ชัน YouTube API
- ฟังก์ชัน Music Controls
- ฟังก์ชันอื่นๆ ของเว็บไซต์

เฉพาะ Mobile view (≤640px) เท่านั้นที่มีการเปลี่ยนแปลง UX

import lpvImage from "../asset/image/LPV.jpg";
import nghgImage from "../asset/image/NGHG.png";

function AboutPage({ showAbout, setShowAbout }) {
  if (!showAbout) return null;

  return (
    <div className="about-modal-overlay" onClick={() => setShowAbout(false)}>
      <div className="about-modal" onClick={(e) => e.stopPropagation()}>
        <button className="close-modal" onClick={() => setShowAbout(false)}>
          <svg width="24" height="24" viewBox="0 0 16 16" fill="currentColor">
            <path d="M2.146 2.854a.5.5 0 1 1 .708-.708L8 7.293l5.146-5.147a.5.5 0 0 1 .708.708L8.707 8l5.147 5.146a.5.5 0 0 1-.708.708L8 8.707l-5.146 5.147a.5.5 0 0 1-.708-.708L7.293 8 2.146 2.854Z" />
          </svg>
        </button>

        <div className="about-content">
          <h2>About Us</h2>
          <p className="about-subtitle">Đội ngũ phát triển Chatbot UIT</p>

          <div className="team-members">
            <div className="member-card">
              <img
                src={lpvImage}
                alt="Lê Phong Vũ"
                className="member-avatar-img"
              />
              <h3>Lê Phong Vũ</h3>
              <p className="member-role">23540046</p>
              <p className="member-description">
                Phát triển giao diện và tích hợp hệ thống chatbot
              </p>
            </div>

            <div className="member-card">
              <img
                src={nghgImage}
                alt="Nguyễn Hải Hoàng Giang"
                className="member-avatar-img"
              />
              <h3>Nguyễn Hải Hoàng Giang</h3>
              <p className="member-role">23540007</p>
              <p className="member-description">
                Phát triển backend và xử lý dữ liệu
              </p>
            </div>
          </div>

          <div className="about-footer">
            <p>© 2025 UIT Chatbot. Dự án phát triển bởi sinh viên UIT.</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default AboutPage;

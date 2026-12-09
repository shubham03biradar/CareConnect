
CREATE TABLE IF NOT EXISTS users (
    user_id VARCHAR(50) PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    phone VARCHAR(20),
    role VARCHAR(30) NOT NULL DEFAULT 'requester',
    status VARCHAR(30) DEFAULT 'active',
    avatar_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS assistance_requests (
    request_id VARCHAR(50) PRIMARY KEY,
    requester_id VARCHAR(50) NOT NULL,
    category VARCHAR(100) NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    address TEXT,
    urgency VARCHAR(30) DEFAULT 'normal',
    status VARCHAR(30) DEFAULT 'pending',
    assigned_volunteer_id VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_requester FOREIGN KEY (requester_id)
        REFERENCES users(user_id),
    CONSTRAINT fk_assigned_volunteer FOREIGN KEY (assigned_volunteer_id)
        REFERENCES users(user_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS request_timeline (
    timeline_id INT AUTO_INCREMENT PRIMARY KEY,
    request_id VARCHAR(50) NOT NULL,
    updated_by VARCHAR(50),
    old_status VARCHAR(30),
    new_status VARCHAR(30) NOT NULL,
    note TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_timeline_request FOREIGN KEY (request_id)
        REFERENCES assistance_requests(request_id),
    CONSTRAINT fk_timeline_user FOREIGN KEY (updated_by)
        REFERENCES users(user_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS feedback (
    feedback_id INT AUTO_INCREMENT PRIMARY KEY,
    request_id VARCHAR(50) NOT NULL,
    submitted_by VARCHAR(100) NOT NULL,
    volunteer_id VARCHAR(50) NOT NULL,
    rating INT NOT NULL,
    comments TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_feedback_request FOREIGN KEY (request_id)
        REFERENCES assistance_requests(request_id),
    CONSTRAINT fk_feedback_volunteer FOREIGN KEY (volunteer_id)
        REFERENCES users(user_id),
    CONSTRAINT chk_feedback_rating CHECK (rating BETWEEN 1 AND 5),
    CONSTRAINT uq_feedback_request UNIQUE (request_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS notifications (
    notification_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(50) NOT NULL,
    title VARCHAR(200) NOT NULL,
    message TEXT NOT NULL,
    notification_type VARCHAR(50),
    is_read BOOLEAN DEFAULT FALSE,
    related_request_id VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_notification_user FOREIGN KEY (user_id)
        REFERENCES users(user_id),
    CONSTRAINT fk_notification_request FOREIGN KEY (related_request_id)
        REFERENCES assistance_requests(request_id)
) ENGINE=InnoDB;

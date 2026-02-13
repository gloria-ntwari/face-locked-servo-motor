
import cv2
import numpy as np
from typing import Tuple, Optional

class UIColors:
    # Modern "Sci-Fi" Palette
    CYAN = (255, 255, 0)      # BGR: Standard Cyan
    TEAL = (200, 200, 0)      # Darker Cyan
    GREEN = (0, 255, 0)       # Success/Locked
    AMBER = (0, 165, 255)     # Warning/Searching
    CRIMSON = (50, 50, 220)   # Error/Unknown/Lost
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    DARK_GRAY = (40, 40, 40)

def draw_corners(
    img: np.ndarray,
    bbox: Tuple[int, int, int, int],
    color: Tuple[int, int, int],
    thickness: int = 2,
    length_factor: float = 0.2
) -> None:
    """Draw corner brackets instead of a full rectangle."""
    x1, y1, x2, y2 = bbox
    w = x2 - x1
    h = y2 - y1
    
    l_w = int(w * length_factor)
    l_h = int(h * length_factor)
    
    # Top-Left
    cv2.line(img, (x1, y1), (x1 + l_w, y1), color, thickness)
    cv2.line(img, (x1, y1), (x1, y1 + l_h), color, thickness)

    # Top-Right
    cv2.line(img, (x2, y1), (x2 - l_w, y1), color, thickness)
    cv2.line(img, (x2, y1), (x2, y1 + l_h), color, thickness)

    # Bottom-Left
    cv2.line(img, (x1, y2), (x1 + l_w, y2), color, thickness)
    cv2.line(img, (x1, y2), (x1, y2 - l_h), color, thickness)

    # Bottom-Right
    cv2.line(img, (x2, y2), (x2 - l_w, y2), color, thickness)
    cv2.line(img, (x2, y2), (x2, y2 - l_h), color, thickness)

def draw_text_with_bg(
    img: np.ndarray,
    text: str,
    xy: Tuple[int, int],
    font_scale: float = 0.6,
    thickness: int = 1,
    color_fg: Tuple[int, int, int] = UIColors.WHITE,
    color_bg: Tuple[int, int, int] = UIColors.BLACK,
    alpha: float = 0.6,
    padding: int = 4
) -> None:
    """Draw text with a semi-transparent background."""
    font = cv2.FONT_HERSHEY_SIMPLEX
    (tw, th), baseline = cv2.getTextSize(text, font, font_scale, thickness)
    
    x, y = xy
    # Background box coords
    box_x1 = x - padding
    box_y1 = y - th - padding
    box_x2 = x + tw + padding
    box_y2 = y + baseline + padding
    
    # Draw background with alpha blending
    if alpha > 0:
        overlay = img.copy()
        cv2.rectangle(overlay, (box_x1, box_y1), (box_x2, box_y2), color_bg, -1)
        cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0, img)
    else:
        cv2.rectangle(img, (box_x1, box_y1), (box_x2, box_y2), color_bg, -1)
        
    cv2.putText(img, text, (x, y), font, font_scale, color_fg, thickness, cv2.LINE_AA)

def draw_header(img: np.ndarray, text: str, color: Tuple[int, int, int] = UIColors.CYAN):
    """Draw a top header bar."""
    H, W = img.shape[:2]
    # Draw top bar background
    cv2.rectangle(img, (0, 0), (W, 40), (0, 0, 0), -1)
    # Draw bottom border of bar
    cv2.line(img, (0, 40), (W, 40), color, 2)
    
    draw_text_with_bg(
        img, 
        text, 
        (10, 28), 
        font_scale=0.7, 
        thickness=2, 
        color_fg=color, 
        color_bg=(0,0,0), 
        alpha=0.0
    )

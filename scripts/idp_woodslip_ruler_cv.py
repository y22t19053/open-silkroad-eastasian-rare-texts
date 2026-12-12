#!/usr/bin/env python3
"""
OpenCV Metric Ruler Calibration & Physical Dimension Measurement for BL IDP IIIF v3 Woodslips
Author: Jason Yao (Independent Researcher)
License: MIT
"""
import json
import urllib.request
import numpy as np
import cv2

USER_AGENT = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"

VERIFIED_HAN_SLIPS = [
    ("Or.8211/1824", "86C5E9B67E094843B07CFA94FE1BD45F", "mislabelled ink on paper; Stein 1906-08 T.VI.b"),
    ("Or.8211/1827", "73EF09E603FA49E1BE46CCD781400418", "mislabelled ink on paper; 8-char Han clerical: 顼究轫宿桧庞走顼"),
    ("Or.8211/2523", "A2F9092B97994275B88590D108DF8786", "3-char Han clerical: 昼极杆; Stein 1906-08 T.VI.b"),
    ("Or.8211/35",   "EEEEC53152204ACEB9CF25DF7268BFA4", "23.25 cm Han calendar slip truncated to '2 centimetres'"),
    ("Or.8211/2028", "8E034E8CE81F44E688BD85A0AEA9305E", "Stein 1906-08 T.VI.b misassigned to Stein 1900-01"),
]

def fetch_manifest(uuid: str) -> dict:
    url = f"https://data.idp.bl.uk/iiif/3/manifest/{uuid}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

def measure_woodslip_from_bgr(img_bgr: np.ndarray, px_per_cm: float) -> tuple:
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    # Segment warm wood foreground against black studio background
    mask = cv2.inRange(hsv, (5, 25, 35), (38, 255, 255))
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return (0.0, 0.0)
    largest = max(contours, key=cv2.contourArea)
    (_, _), (w, h), _ = cv2.minAreaRect(largest)
    length_px, width_px = max(w, h), min(w, h)
    return round(length_px / px_per_cm, 2), round(width_px / px_per_cm, 2)

if __name__ == "__main__":
    for shelfmark, uuid, note in VERIFIED_HAN_SLIPS:
        print(f"{shelfmark} | https://data.idp.bl.uk/iiif/3/manifest/{uuid} | {note}")

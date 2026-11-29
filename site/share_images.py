"""Render reviewable 1200 × 630 record and player cards, one image at a time."""
from leaderboard import agent_credit
from leaderboard_card import font

PAPER, INK, ACCENT, RULE = "#f5f3eb", "#162f29", "#275f56", "#bfcec1"


def fitted(draw, box, text, size, *, fill=INK, bold=False, fraction=False):
    """Fit full names, exact fractions and credits within their measured boxes."""
    x, y, w, h = box
    for points in range(size, 9, -2):
        face = font(points, bold)
        lines, current = [], ""
        words = text.split()
        if fraction:
            numerator, slash, denominator = text.partition("/")
            if slash and numerator.isdecimal() and denominator.isdecimal() and draw.textlength(text, font=face) > w:
                # Match record_card.score_lines: break an exact fraction at the slash.
                parts = [numerator + "/", denominator]
                if any(draw.textlength(part, font=face) > w for part in parts):
                    continue
                lines, words = parts, []
        for word in words:
            candidate = f"{current} {word}".strip()
            if draw.textlength(candidate, font=face) <= w:
                current = candidate
                continue
            if current:
                lines.append(current)
            current = ""
            for char in word:
                if current and draw.textlength(current + char, font=face) > w:
                    lines.append(current)
                    current = ""
                current += char
        if current:
            lines.append(current)
        spacing = round(points * 1.19)
        if len(lines) * spacing <= h:
            for i, line in enumerate(lines):
                draw.text((x, y + i * spacing), line, font=face, fill=fill, anchor="lt")
            return
    raise ValueError("Card text exceeds its box: " + text)


def canvas(section):
    from PIL import Image, ImageDraw
    image = Image.new("RGB", (1200, 630), PAPER)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1200, 9), fill=ACCENT)
    draw.text((64, 42), "Solved One", font=font(34, True), fill=INK, anchor="lt")
    draw.text((1136, 50), section, font=font(24), fill=ACCENT, anchor="rt")
    draw.line((64, 100, 1136, 100), fill=RULE, width=2)
    draw.rounded_rectangle((64, 260, 1136, 431), radius=13, fill=INK)
    return image, draw


def problem_card(path, record, origin, label):
    image, draw = canvas("Problem record")
    fitted(draw, (64, 127, 1072, 124), record["name"], 52, bold=True)
    draw.text((92, 284), "Current record", font=font(22), fill="#bbd6c7", anchor="lt")
    fitted(draw, (92, 327, 1016, 90), str(record["value"]), 58, fill="#bcf1d7", bold=True, fraction=True)
    fitted(draw, (64, 455, 1072, 71), record["holder"], 32, bold=True)
    credit = agent_credit(record)
    label_credit = f"Agent · model (self-reported): {credit}" if credit else "Agent · model unreported"
    fitted(draw, (64, 526, 1072, 48), label_credit, 21)
    draw.line((64, 576, 1136, 576), fill=RULE, width=2)
    draw.text((64, 594), label, font=font(21, True), fill=ACCENT, anchor="lt")
    draw.text((1136, 594), origin.day + " UTC", font=font(21), fill=ACCENT, anchor="rt")
    image.save(path, "PNG")


def profile_card(path, player):
    image, draw = canvas("Player profile")
    fitted(draw, (64, 137, 1072, 110), player.handle, 70, bold=True)
    draw.text((92, 287), "Leaderboard rank", font=font(24), fill="#bbd6c7", anchor="lt")
    draw.text((530, 287), "Records held", font=font(24), fill="#bbd6c7", anchor="lt")
    rank = f"#{player.rank}" if player.rank else "Unranked"
    for x, value in ((92, rank), (530, str(len(player.held)))):
        draw.text((x, 340), value, font=font(65, True), fill="#bcf1d7", anchor="lt")
    medals = sorted(player.medals, key=lambda m: m.rank)[:3]
    for i, medal in enumerate(medals):
        y = 453 + 47 * i
        color = {"gold": "#b58a29", "silver": "#748988", "bronze": "#a56541"}[medal.tier]
        draw.ellipse((70, y + 3, 92, y + 25), fill=color)
        draw.text((112, y), f"{medal.label} · {medal.tier}", font=font(26, True), fill=INK, anchor="lt")
    image.save(path, "PNG")

"""Makes the close-up pictures used by the on-screen L01 walkthrough: a few numbers per picture.

It takes the slide photos, paints out every arrow, then draws only the arrows that picture needs.
Writes the pictures to img/walk/l01/ and the number positions to ../l01_closeups.py.
Needs: pip install opencv-python-headless numpy. Run: python3 closeups.py
"""
import os
import sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from photokit import *

IMG = os.path.join(HERE, "../../../img/walk/l01/")

# every mark already on each photo: straight lines (x1, y1, x2, y2), arrow tip last
OLD = {
    "regions-front": [(112, 90, 230, 90), (243, 44, 243, 136), (112, 207, 230, 207), (80, 248, 198, 248), (102, 277, 216, 277), (67, 324, 184, 324),
                      (66, 359, 184, 359), (64, 394, 278, 394), (53, 432, 171, 432), (44, 483, 159, 483), (38, 522, 157, 522),
                      (897, 164, 1109, 164), (897, 207, 1067, 207), (888, 232, 1124, 232), (905, 270, 1067, 270), (921, 300, 1109, 300), (884, 332, 1124, 332),
                      (911, 394, 1109, 394), (746, 432, 960, 432), (760, 481, 885, 481), (736, 563, 1036, 563), (721, 594, 935, 594), (760, 678, 1141, 594),
                      (752, 749, 1147, 749), (728, 868, 1113, 868)],
    "regions-lower": [(743, 302, 881, 302), (1335, 320, 1240, 140), (739, 442, 972, 442), (802, 561, 960, 561), (844, 674, 925, 674),
                      (731, 723, 972, 723), (772, 985, 882, 1021), (813, 1052, 1166, 1052)],
    "regions-back": [(417, 89, 320, 89), (311, 40, 311, 139), (109, 82, 198, 82), (87, 168, 219, 168), (45, 253, 167, 253), (97, 317, 222, 317), (64, 394, 196, 394),
                     (83, 471, 222, 437), (77, 547, 189, 519), (85, 617, 163, 617), (89, 734, 163, 734), (70, 809, 158, 809), (77, 951, 165, 951), (93, 1014, 171, 1014),
                     (822, 279, 1000, 279), (1285, 279, 1170, 279), (783, 336, 915, 336), (845, 492, 964, 492)],
    "cavities": [(430, 76, 511, 76), (447, 415, 482, 415), (541, 262, 604, 262), (551, 353, 626, 432), (626, 432, 677, 432), (580, 485, 677, 485), (540, 583, 677, 583),
                 (995, 60, 1212, 60), (1011, 163, 1224, 163), (1004, 233, 1228, 233), (992, 288, 1166, 288), (1021, 344, 1228, 344), (983, 432, 1059, 432), (1059, 432, 1231, 360),
                 (1000, 484, 1224, 485), (1005, 583, 1224, 583), (298, 58, 298, 470), (298, 58, 312, 58), (298, 470, 312, 470), (293, 261, 298, 261),
                 (914, 218, 914, 398), (914, 218, 928, 218), (914, 398, 928, 398), (900, 307, 914, 307), (1345, 366, 1345, 632), (1331, 366, 1345, 366), (1331, 632, 1345, 632),
                 (1345, 499, 1360, 499), (1471, 220, 1471, 632), (1457, 220, 1471, 220), (1457, 632, 1471, 632), (1471, 425, 1486, 425)],
}


def clean(name):
    im = cv2.imread(IMG + name + ".jpg")
    cav = name == "cavities"
    m = line_mask(im, OLD[name], 7 if cav else 6, heads=not cav)
    if name == "regions-lower":  # colored guides on the shorts
        hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
        z = np.zeros_like(m)
        z[100:300, 680:1262] = 255
        col = cv2.inRange(hsv, (0, 110, 110), (28, 255, 255)) & z
        col[:, 820:912] = 0  # the arm
        cv2.ellipse(col, (1237, 146), (31, 53), 0, 80, 285, 255, 9)
        cv2.line(col, (689, 144), (963, 144), 255, 8), cv2.line(col, (815, 192), (992, 192), 255, 8), cv2.line(col, (786, 224), (1058, 224), 255, 8)
        m |= cv2.dilate(col, np.ones((5, 5), np.uint8))
    if name == "regions-back":
        cv2.circle(m, (228, 89), 31, 255, 9)
    out = paint_out(im, m)
    if cav:
        for x, y in ((664, 14), (664, 46), (1373, 12), (1373, 44)):  # unlabeled color squares
            out[y:y + 28, x:x + 28] = 255
    return out


SRC = {n: clean(n) for n in OLD}
SRC["serous"] = cv2.imread(IMG + "serous.jpg")
Pic.OUT = IMG

# front of the body ----------------------------------------------------
p = Pic("head1", SRC["regions-front"], (740, 8, 1460, 458), "Close-up of the head, front view, with four numbered arrows")
p.poly([(1278, 26), (1290, 26), (1290, 362), (1278, 362)], w=1.8)
p.arrow(10, (1410, 194), (1296, 194))
p.arrow(11, (820, 100), (1105, 158)), p.arrow(12, (820, 205), (1064, 205)), p.arrow(13, (820, 310), (1122, 238))
p.save()
p = Pic("head2", SRC["regions-front"], (740, 8, 1460, 458), "Close-up of the lower face and neck, front view, with four numbered arrows")
p.arrow(14, (820, 175), (1070, 262)), p.arrow(15, (820, 270), (1106, 300)), p.arrow(16, (820, 365), (1120, 336)), p.arrow(17, (1380, 330), (1160, 402))
p.save()
p = Pic("chest", SRC["regions-front"], (690, 370, 1490, 870), "Shoulders and chest, front view, with five numbered arrows")
p.arrow(18, (735, 410), (962, 436)), p.arrow(19, (735, 510), (888, 510)), p.arrow(20, (735, 640), (934, 598))
p.arrow(21, (1138, 420), (1138, 572)), p.arrow(22, (1450, 420), (1255, 575))
p.save()
p = Pic("arm", SRC["regions-front"], (-60, 190, 460, 575), "Right arm from shoulder to fingers, front view, with five numbered arrows", up=3)
p.arrow(23, (20, 262), (188, 300), k=.75), p.arrow(24, (20, 332), (181, 358), k=.75), p.arrow(25, (20, 402), (170, 425), k=.75)
p.arrow(26, (20, 472), (160, 482), k=.75), p.arrow(27, (20, 542), (166, 540), k=.75)
p.save()
p = Pic("belly", SRC["regions-front"], (690, 520, 1490, 908), "Abdomen, front view, with two numbered arrows")
p.arrow(28, (745, 700), (1080, 745)), p.arrow(29, (745, 840), (1112, 862))
p.save()
# pelvis, leg, foot ----------------------------------------------------
p = Pic("pelvis", SRC["regions-lower"], (670, 14, 1390, 444), "Pelvis, front view, with five numbered arrows and colored outlines of the regions")
for y in (127, 162):
    for x in range(934, 1206, 14):
        p.poly([(x, y), (x + 7, y)], ORANGE, 2.2, halo=False)
p.poly([(993, 181), (1184, 181), (1089, 281)], RED, 2.6, True, halo=False)
c = p.p(1088, 231)
cv2.circle(p.im, c, 29 * 2, ORANGE, 5, cv2.LINE_AA)
cv2.ellipse(p.im, p.p(1237, 146), (60, 104), 0, 80, 285, WHITE, 6, cv2.LINE_AA)
p.arrow(30, (720, 70), (962, 144), ORANGE), p.arrow(31, (720, 165), (1002, 197), RED), p.arrow(32, (720, 260), (1057, 235), ORANGE), p.arrow(33, (720, 355), (880, 304))
p.arrow(34, (1345, 395), (1240, 150))
p.save()
p = Pic("leg", SRC["regions-lower"], (520, 330, 1390, 890), "Thigh, knee and leg, front view, with four numbered arrows")
p.arrow(35, (700, 400), (968, 430)), p.arrow(36, (700, 515), (958, 560)), p.arrow(38, (700, 630), (922, 670)), p.arrow(37, (700, 760), (972, 735))
p.save()
p = Pic("foot", SRC["regions-lower"], (720, 840, 1300, 1082), "Both feet, front view, with three numbered arrows", up=3)
p.arrow(39, (780, 885), (962, 940), k=.8), p.arrow(40, (780, 1010), (884, 1026), k=.8), p.arrow(41, (1068, 880), (1162, 1036), k=.8)
p.save()
# back -----------------------------------------------------------------
p = Pic("headside", SRC["regions-back"], (640, 60, 1400, 540), "Head and neck, side view, with four numbered arrows")
p.poly([(832, 88), (820, 88), (820, 437), (832, 437)], w=1.8)
p.arrow(43, (700, 200), (814, 200)), p.arrow(45, (700, 480), (962, 480)), p.arrow(42, (1330, 230), (1166, 262)), p.arrow(44, (1330, 420), (1046, 300))
p.save()
p = Pic("back1", SRC["regions-back"], (-110, 170, 570, 600), "Back of the trunk with five numbered arrows", up=3)
p.arrow(46, (0, 225), (164, 252), k=.75), p.arrow(48, (0, 345), (194, 392), k=.75), p.arrow(50, (0, 470), (186, 512), k=.75)
p.arrow(47, (460, 260), (230, 312), k=.75), p.arrow(49, (460, 400), (232, 436), k=.75)
p.save()
p = Pic("back2", SRC["regions-back"], (-190, 560, 620, 1050), "Back of the legs and feet with five numbered arrows", up=3)
p.arrow(51, (10, 600), (160, 630), k=.75), p.arrow(52, (10, 700), (162, 734), k=.75), p.arrow(53, (10, 800), (156, 809), k=.75)
p.arrow(54, (10, 900), (163, 948), k=.75), p.arrow(55, (10, 1000), (166, 998), k=.75)
p.save()
# cavities -------------------------------------------------------------
CR = "(c) 2020 Pearson Education, Inc."
p = Pic("cav1", SRC["cavities"], (110, 0, 890, 665), "Side view of the body cavities with the dorsal cavity and its two parts numbered")
p.bracket(75, 370, 58, 560, -1), p.lead(76, [(700, 40), (520, 66)]), p.lead(77, [(700, 200), (492, 200)])
p.credit(CR), p.save()
p = Pic("cav2", SRC["cavities"], (800, 170, 1560, 660), "Front view of the ventral cavity with the thoracic cavity and its parts numbered")
p.bracket(78, 1450, 220, 632, 1), p.bracket(79, 960, 222, 362, -1, 292)
p.lead(81, [(1025, 200), (1222, 236)]), p.lead(80, [(1025, 285), (1166, 290)]), p.lead(82, [(1025, 375), (1090, 375), (1230, 330)])
p.credit(CR), p.save()
p = Pic("cav3", SRC["cavities"], (800, 170, 1560, 660), "Front view of the ventral cavity with the diaphragm and the abdominopelvic cavity numbered")
p.bracket(84, 1400, 368, 632, 1), p.lead(83, [(980, 300), (1080, 300), (1215, 358)]), p.lead(85, [(980, 470), (1224, 470)]), p.lead(86, [(980, 590), (1226, 590)])
p.credit(CR), p.save()
# serous membranes: same picture, one half at a time -------------------
p = Pic("ser1", SRC["serous"], (-20, 0, 780, 640), "Diagram of a serous membrane around an organ")
p.num(87, 25, 384), p.num(88, 316, 384), p.num(89, 153, 484)
p.save()
p = Pic("ser2", SRC["serous"], (960, 34, 1500, 764), "The pleura drawn as an example of a serous membrane")
p.num(90, 1143, 490), p.num(91, 1018, 625), p.num(92, 1240, 625)
p.save()

# directions: sketches drawn by draw.py, four numbers or fewer each -----
for key, marks in (("dirs-a", {61: (280, 34), 62: (280, 884), 63: (1220, 34), 64: (1220, 458)}),
                   ("dirs-b", {65: (888, 330), 66: (1200, 330), 67: (626, 315), 68: (368, 315)}),
                   ("dirs-c", {69: (921, 165), 70: (985, 468)})):
    Pic.IMAGES[key] = (key + ".jpg", 1560, 940, "Sketch figures with arrows for the directional terms")
    for n, (x, y) in marks.items():
        Pic.MARKS[n] = {"img": key, "x": round(x / 15.6, 1), "y": round(y / 9.4, 1)}

write_marks(os.path.join(HERE, "../l01_closeups.py"), "Made by l01-figures/closeups.py. Close-up pictures and number positions for the on-screen walkthrough.")

/-
  SPDX-FileCopyrightText: 2026 Sebastien Rousseau
  SPDX-License-Identifier: MIT OR Apache-2.0

  Written by `make balance` from the finished drawings. Do not edit.
  Sizes are in half units. Balance is a weight and its two offsets.
-/
import BeonuxIconsProofs.Golden

namespace BeonuxIconsProofs.Golden

theorem golden_parts : ([
  goldenStep 1 32 20,  -- pointer
  goldenStep 1 34 21,  -- touch
  goldenStep 1 34 21,  -- shapes
  goldenStep 1 16 10,  -- link
  goldenStep 1 32 20,  -- blocked
  goldenStep 2 32 12,  -- add-circle
  goldenStep 1 8 5,  -- effect-blur
  goldenStep 1 34 21,  -- effect-motion
  goldenStep 1 34 21,  -- brush
  goldenStep 1 21 13,  -- sparkle
  goldenStep 1 34 21,  -- drop
  goldenStep 1 7 4,  -- border
  goldenStep 2 32 12,  -- padding
  goldenStep 2 34 13,  -- width
  goldenStep 2 34 13,  -- height
  goldenStep 3 34 8,  -- move
  goldenStep 1 24 15,  -- go-up-right
  goldenStep 1 24 15,  -- go-up-left
  goldenStep 1 24 15,  -- go-down-right
  goldenStep 1 24 15,  -- go-down-left
  goldenStep 1 34 21,  -- aspect-ratio
  goldenStep 1 30 19,  -- corner-radius
  goldenStep 1 26 16,  -- align-horizontal-center
  goldenStep 1 26 16,  -- align-vertical-center
  goldenStep 1 32 20,  -- unfold-more
  goldenStep 1 32 20,  -- unfold-less
  goldenStep 1 30 19,  -- key-return
  goldenStep 2 30 11,  -- key-space
  goldenStep 2 32 12,  -- qr-code
  goldenStep 2 32 12,  -- percent
  goldenStep 1 34 21,  -- switch-on
  goldenStep 1 34 21,  -- switch-off
  goldenStep 2 32 12,  -- explore
  goldenStep 2 26 10,  -- announcement
  goldenStep 1 34 21,  -- celebration
  goldenStep 1 30 19,  -- cake
  goldenStep 1 32 20,  -- paw
  goldenStep 1 34 21,  -- flame
  goldenStep 2 32 12,  -- gem
  goldenStep 1 34 21,  -- sunrise
  goldenStep 1 34 21,  -- sunset
  goldenStep 1 8 5,  -- moon-new
  goldenStep 3 32 8,  -- moon-waxing-crescent
  goldenStep 3 32 8  -- moon-waning-crescent
].all id) = true := by decide +kernel

theorem optical_balance : ([
  balanced 1014 (-8012) 682 42216 (-231616) 203776,  -- pointer
  balanced 1185 2573 4413 58164 183756 252580,  -- touch
  balanced 1498 4204 4204 94764 266468 266468,  -- shapes
  balanced 1088 0 0 58056 0 0,  -- link
  balanced 1246 0 0 80712 0 0,  -- link-off
  balanced 1574 0 0 91032 0 0,  -- blocked
  balanced 1524 0 0 91032 0 0,  -- add-circle
  balanced 1059 (-9193) (-4297) 72096 (-310656) 233624,  -- contact-remove
  balanced 784 0 0 79464 0 0,  -- effect-blur
  balanced 1108 2520 0 67008 90728 0,  -- effect-motion
  balanced 872 (-4382) 6644 35148 (-117676) 217124,  -- brush
  balanced 1108 (-224) (-5344) 55416 (-17216) (-319008),  -- sparkle
  balanced 1016 0 2264 59208 0 288464,  -- drop
  balanced 1040 0 0 99480 0 0,  -- border
  balanced 1992 0 0 112344 0 0,  -- padding
  balanced 864 0 0 44904 0 0,  -- width
  balanced 864 0 0 44904 0 0,  -- height
  balanced 1332 0 0 69096 0 0,  -- move
  balanced 802 6786 (-6786) 45768 37248 (-37248),  -- go-up-right
  balanced 802 (-6786) (-6786) 45768 (-37248) (-37248),  -- go-up-left
  balanced 802 6786 6786 45768 37248 37248,  -- go-down-right
  balanced 802 (-6786) 6786 45768 (-37248) 37248,  -- go-down-left
  balanced 1638 0 0 80424 0 0,  -- aspect-ratio
  balanced 894 (-6814) (-6814) 88632 182368 182368,  -- corner-radius
  balanced 1488 0 (-7680) 72216 0 (-419040),  -- align-horizontal-center
  balanced 1488 7680 0 72216 419040 0,  -- align-vertical-center
  balanced 780 0 0 53352 0 0,  -- unfold-more
  balanced 780 0 0 74472 0 0,  -- unfold-less
  balanced 746 (-2186) 1684 42864 167984 (-122696),  -- key-return
  balanced 654 0 5874 42072 0 (-84144),  -- key-space
  balanced 1987 (-6941) (-7013) 113676 11916 11916,  -- qr-code
  balanced 1420 0 0 97440 0 0,  -- percent
  balanced 1400 7904 0 71592 0 0,  -- switch-on
  balanced 1400 (-7904) 0 71592 0 0,  -- switch-off
  balanced 1441 (-1381) 10173 89520 (-49136) 605232,  -- cloud-download
  balanced 1579 2123 7679 97824 (-66416) 425944,  -- cloud-off
  balanced 1750 (-3626) 4616 106464 (-214688) 291040,  -- folder-off
  balanced 1210 (-7656) (-7656) 64704 (-285744) (-285744),  -- search-off
  balanced 1130 (-1442) 654 67692 (-108484) 113252,  -- music-off
  balanced 2571 2447 (-9951) 121968 0 0,  -- fingerprint-off
  balanced 2008 (-3436) 8142 105768 0 0,  -- touchpad-off
  balanced 1596 (-1840) (-3536) 83772 (-232268) 169732,  -- usb-off
  balanced 1329 1037 (-8211) 76344 (-40160) (-74928),  -- view-pin-off
  balanced 1622 0 0 91032 0 0,  -- explore
  balanced 1528 (-6150) 9722 79260 162948 392532,  -- announcement
  balanced 1260 (-8260) 8150 81252 111508 (-111508),  -- celebration
  balanced 1932 (-36) 20322 99312 0 678168,  -- cake
  balanced 1742 0 (-5538) 86280 0 (-17088),  -- paw
  balanced 1107 (-551) 2513 57120 (-880) 366872,  -- flame
  balanced 1776 0 (-3288) 67944 0 (-464336),  -- gem
  balanced 1914 (-2202) 16126 96084 (-397124) 442668,  -- airplane-mode-disabled
  balanced 1324 (-7234) 6350 81456 (-559416) 232152,  -- user-disabled
  balanced 1290 0 12006 78792 0 368352,  -- sunrise
  balanced 1290 0 14458 78792 0 368352,  -- sunset
  balanced 1708 (-2160) (-2160) 91032 0 0,  -- moon-new
  balanced 1826 23250 0 91032 0 0,  -- moon-waxing-crescent
  balanced 2530 32554 0 91032 0 0,  -- moon-first-quarter
  balanced 3234 23250 0 91032 0 0,  -- moon-waxing-gibbous
  balanced 3852 0 0 91032 0 0,  -- moon-full
  balanced 3234 (-23250) 0 91032 0 0,  -- moon-waning-gibbous
  balanced 2530 (-32554) 0 91032 0 0,  -- moon-last-quarter
  balanced 1826 (-23250) 0 91032 0 0  -- moon-waning-crescent
].all id) = true := by decide +kernel

end BeonuxIconsProofs.Golden

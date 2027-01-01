---
name: tianji-ziwei-almanac
description: Deterministic Zi Wei Dou Shu (Purple Star Astrology), 64-Hexagram Yangzhai Feng Shui, and 2027 Fire Goat (Ding-Wei) calendar rules for accurate birth-year zodiac, solar-term (Lichun vs Lunar New Year), DST, and annual Si Hua analysis. Use when a user asks about Chinese astrology, Zi Wei Dou Shu charts, 2027 Fire Goat zodiac timing, Tai Sui, or classical Feng Shui hexagrams.
---

# Tianji Ziwei Almanac & Purple Star Astrology

Prevent LLM hallucinations on Chinese lunisolar calendars, solar-term year boundaries, and Zi Wei Dou Shu (紫微斗数) Four Transformations (四化) by applying deterministic calendar rules before interpretation.

## When to use this skill

- The user asks for a 2027 Fire Goat (Ding-Wei / 丁未年) zodiac forecast, Tai Sui check, or best/caution months.
- The user was born in January/February (near Lichun vs Lunar New Year) or in Mainland China during 1986–1991 Daylight Saving Time (DST) and wants an accurate chart or zodiac sign.
- The user wants a Zi Wei Dou Shu (Purple Star Astrology) natal/decade/annual reading or an Eight Mansions / 64-Hexagram Yangzhai house layout check.

## Core deterministic calendar rules (2027 Ding-Wei / Fire Goat)

1. **Exact 2027 year boundaries (never guess):**
   - **Lichun (Start of Spring / 立春)**: `2027-02-04 09:46 UTC+8` (BaZi / Solar-Term school flips to Ding-Wei Fire Goat here).
   - **Lunar New Year (正月初一)**: `2027-02-06` (Zi Wei Dou Shu lunar-year school flips here).
   - For births on Feb 4–5, 2027, always flag the 48-hour school boundary explicitly.
2. **2027 Ding-Wei Four Transformations (丁干四化):**
   - **Tai Yin Hua Lu (太阴化禄)** — steady compounding wealth, real-estate/cashflow patience, behind-the-scenes assets.
   - **Tian Tong Hua Quan (天同化权)** — active comfort upgrade, turning passive stability into initiative.
   - **Tian Ji Hua Ke (天机化科)** — strategic clarity, writing, engineering, advisory reputation.
   - **Ju Men Hua Ji (巨门化忌)** — contract friction, miscommunication, verbal disputes; verify terms in writing.
3. **2027 Tai Sui zodiacs (犯太岁):**
   - **Goat (未)**: Benmingnian (值太岁 — sitting on Tai Sui).
   - **Ox (丑)**: Chong Tai Sui (冲太岁 — direct clash, major transition).
   - **Rat (子)**: Hai Tai Sui (害太岁 — subtle friction/trust gaps).
   - **Dog (戌)**: Xing/Po Tai Sui (刑/破太岁 — rule/contract friction).
   - *(Note: Dragon/辰 is also included under broad-school minor Po Tai Sui in some folk almanacs.)*
4. **China 1986–1991 DST correction:**
   - For Mainland China births between April and September in 1986–1991, subtract 1 hour before mapping the two-hour Shi Chen (时辰), and convert local longitude to True Solar Time when near a two-hour boundary.

## Output discipline

- State the exact calendar coordinates first (Solar date, Lunar date, Stem-Branch year, Lichun/DST edge check).
- Ground every claim in concrete life domains: career, cashflow, relationships, and health/energy.
- Translate classical terms into clear modern language; avoid vague platitudes or fatalistic fear-mongering.
- Remind users that readings are for cultural study and self-reflection, not medical, legal, or financial advice.

## Open-source companion & live calculator

- MIT repository & Remote MCP (`/mcp`): https://github.com/xuejinwei97/tianji-ziwei-skill
- Live 5-language interactive 2027 calculator & reference tables: https://tianji-ziwei-a26.pages.dev/en/2027/

# Phase 0 — Cost, Parts Availability, and Candidate Feasibility Screen

**Price-screen date:** 24 December 2026  
**Currency:** PKR unless stated otherwise.  
**Purpose:** public-listing comparison to test feasibility, not a procurement quote or approved budget.

## 1. Demonstrator comparison

| Criterion | Recirculating pump loop | Process-cooling loop | Production-utility loop |
|---|---|---|---|
| Industrial relevance | Strong for a bounded pumping utility; transferable only to similar pump-service mechanisms | Strong where heat rejection/cooling is the target | Potentially strongest process context, but highly application-specific |
| Measurability | Flow, head/pressure, DC power, pump/water/ambient temperature | Requires flow, inlet/outlet temperature, heat-load and likely exchanger measurements | Requires several process-specific input/output measurements |
| Repeatability | Good potential with fixed loop geometry and stable reservoir level | Moderate; thermal storage and heat-load stabilisation lengthen runs | Lower until process stages and operating states are tightly controlled |
| Safety | Manageable only with reviewed low-voltage electrics, water containment, pressure-rated fittings and supervision | Additional hot-fluid/thermal hazards | Highest complexity and hazard-review burden |
| Parts availability | Hobby sensors and controllers appear in Pakistani retail listings; pump and calibrated pressure transmitter remain supplier-dependent | More plumbing/thermal components; availability depends on exchanger and heat-load design | Process-specific hardware and sensors likely require more procurement |
| Cost exposure | Low-cost digital acquisition candidate available; selected wet/wet DP candidate is a high-cost imported instrument and pump/supply/plumbing still need landed quotes | Higher than pump loop because it adds controlled heat source/sink, exchanger and additional instrumentation | Highest likely capital and integration cost |
| Model correspondence | Direct mapping to Phase 1 electrical, hydraulic, thermal and service variables | Good thermal mapping but adds heat-transfer and energy-input terms | Many model states and dependencies; poor fit for an initial bounded baseline |
| Overall concept decision | **Retain provisionally** | Keep as later extension | Defer |

The pump loop is preferred because its initial service variable is directly measurable and its baseline equations are relatively transparent. This is a feasibility judgment, not a claim that pumping is the most representative system for every industrial process.

## 2. Public price observations

| Candidate item | Public listing observed | Indicative price | Confidence / limitation |
|---|---|---:|---|
| ADS1115 16-bit ADC module | Alpha Electronics Pakistan; Robostan; Arduino.pk | PKR 700–940 | Hobby module, not a calibrated DAQ; validate exact board, ADC chip, reference and gain |
| Raspberry Pi Pico 2 | Robostan Pakistan; another Robostan listing | PKR 2,100–2,580 | Board listing; check genuine board and stock before ordering |
| YF-S201 flow sensor | Robostan; RoboChacha; Electronation | PKR 625–769 | Vendor specifications vary; calibrate the actual delivered unit |
| Waterproof DS18B20 probe | Alpha Electronics; Robostan | PKR 280–300 each | Generic probe identity and encapsulation quality uncertain; calibrate full probe assembly |
| INA260 breakout, Adafruit product 4226 | Adafruit official store | USD 9.95; about PKR 2,751 at NBP TT selling rate | Import, shipping and tax excluded; not a local Pakistan retail quotation |
| TOPSFLO TL-B10-C12-0905 pump | TOPSFLO manufacturer supplies specifications but no public price. Wholesale catalogue lists TL-B10 series at USD 15.32/kit; eBay exact-code listing at USD 29.99 is an open-box US listing | Rough conversion PKR 4,230–8,290 | Not a delivered Pakistan quote; wholesale availability, condition, exact production revision and shipping require written confirmation |
| Setra Model 230 wet/wet DP transmitter, MPN 2301010PD2F2DB | RS: USD 1,181.30 (out of stock/backorder); Instrumart part listing: USD 1,325.72 | About PKR 326,629–366,562 at NBP TT selling rate, before all landed costs | Foreign public price range only; exact Pakistan quote/availability unknown; confirm exact output and production revision with Setra/distributor |
| MCC USB-1608FS-Plus DAQ | Digilent official product page variants | USD 459 on the standard page and USD 471 on a currency-specific page; about PKR 126,914–130,172 at NBP TT selling rate | High-end alternative; listing prices differ by page/locale; shipping, duty and tax excluded |

The NBP 24 December 2026 ready-transaction TT selling rate was PKR 276.50/USD. Digilent's standard product page displayed USD 459, while its currency-specific page displayed USD 471; the range above preserves that listing discrepancy. Foreign-price conversions are arithmetic planning values, not a promise of bank conversion, card rate, customs valuation, or landed cost. <https://www.nbp.com.pk/RateSheetFiles/NBP-RateSheet-24-12-2026.pdf>

Primary price/technical links:
- ADS1115: https://alphaelectronics.pk/product/ads1115-16-bit-adc-4-channel-module-with-pga/ ; https://robostan.pk/products/ads1115-16-bit-adc-4-channel-module-with-pga ; https://arduino.pk/product/ads1115/
- Pico 2: https://robostan.pk/products/raspberry-pi-pico-2 ; https://robostan.pk/collections/raspberry-pi-pakistan
- YF-S201: https://robostan.pk/collections/sensors-pakistan ; https://electronation.pk/product-category/sensors/page/2/
- DS18B20: https://alphaelectronics.pk/product/ds18b20-waterproof-temperature-sensor-with-1-m-cable/ ; https://robostan.pk/products/ds18b20-water-proof
- INA260: https://www.adafruit.com/product/4226
- Pump: https://www.topsflo.com/brushless-dc-pump/brushless-dc-pump.html ; https://www.foreign-trade.com/wholesale/TL-B10-Centrifugal-Circulation-Mini-Brushless_406473.html ; https://www.ebay.com/itm/167603758689
- MCC DAQ: https://digilent.com/shop/mcc-usb-1608fs-plus-simultaneous-usb-daq-device/
- Setra Model 230: https://www.setra.com/product/model-230 ; [Instrumart price listing](https://www.instrumart.com/products/all-part-numbers/35196) ; MPN price listing: https://us.rs-online.com/product/setra-systems-inc-/2301010pd2f2db/74957988/

## 3. Partial acquisition subtotal — ADS1115 route

A limited subtotal for three waterproof DS18B20 probes (PKR 280–300 each), YF-S201, ADS1115, Pico 2 and one INA260 is approximately **PKR 7,016–7,940** using the public listings above. Adding the Setra Model 230 foreign-listing conversion gives a core measurement-electronics-plus-DP-sensor subtotal of roughly **PKR 333,645–374,502** before shipping, duties, taxes, bank/card spread and local distributor margin. This excludes the pump, 12 V supply, electrical protection, wiring, divider/protection network, tubing, fittings, reservoir, enclosure, reference standards and commissioning costs. The sensor listing is backorder and this is not a delivered Pakistan quote or total apparatus budget.

Substituting the MCC USB-1608FS-Plus for the ADS1115 adds roughly PKR 126,000–130,000 to the public-listing arithmetic before import costs. The MCC device has stronger simultaneous-channel DAQ capabilities; the ADS1115 route is an economical low-rate candidate only. The choice must be made from the required measurement uncertainty, common-mode constraints, transient bandwidth and synchronization—not price alone.

## 4. Decision and procurement hold points

1. Retain the pump loop as the Phase 0 concept.
2. Prefer an ADS1115/Pico data-interface candidate for the steady baseline, with the MCC DAQ retained as a higher-end alternative if uncertainty, isolation and transient tests justify it.
3. Treat Setra Model 230 (0–10 psid) as the preferred wet/wet pressure candidate for quotation, with Honeywell FP5000 NDW1KF,... retained as a valid alternative; compare controlled datasheets, line-pressure error, availability and local quotes before purchase.
4. Obtain written quotations for the exact pump revision, Setra Model 230 pressure transmitter (or a fully verified equivalent), and certified isolated 12 V supply.
5. Confirm pump startup/inrush current, continuous pressure, pump ports and fittings; do not calculate fuse/cable/current-limit values from rated current alone.
6. Do not publish a total PKR BOM until the pressure transmitter, supply, plumbing, protection, calibration references and landed costs are known.
7. No purchase, assembly or energising is approved by this price screen.

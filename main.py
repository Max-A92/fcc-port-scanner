import port_scanner

print("=== SCHNELLE TESTS ===")

print("Test 1: Google DNS (fast)")
result1 = port_scanner.get_open_ports("8.8.8.8", [53, 53])
print(f"Offene Ports: {result1}")
print()

print("Test 2: Google HTTPS (fast)")
result2 = port_scanner.get_open_ports("google.com", [443, 443])
print(f"Offene Ports: {result2}")
print()

print("Test 3: Verbose - Google DNS")
result3 = port_scanner.get_open_ports("8.8.8.8", [53, 53], True)
print(result3)
print()

print("Test 4: Fehler - Ungültige URL")
result4 = port_scanner.get_open_ports("invalidurl123", [80, 80])
print(result4)
print()

print("Test 5: Fehler - Ungültige IP")
result5 = port_scanner.get_open_ports("999.999.999.999", [80, 80])
print(result5)
print()

print("=== ORIGINALE TESTS (langsam) ===")

print("Test 6: Original Test 1")
result6 = port_scanner.get_open_ports("209.216.230.240", [440, 445])
print(f"Offene Ports: {result6}")
print()

print("Test 7: StackOverflow")
result7 = port_scanner.get_open_ports("www.stackoverflow.com", [80, 80])
print(f"Offene Ports: {result7}")
print()

print("ALLE TESTS ABGESCHLOSSEN!")
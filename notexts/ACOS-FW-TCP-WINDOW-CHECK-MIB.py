#
# PySNMP MIB module ACOS-FW-TCP-WINDOW-CHECK-MIB (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/a10/ACOS-FW-TCP-WINDOW-CHECK-MIB
# Produced by pysmi-1.1.12 at Thu May 28 06:54:20 2026
# On host runnervmg397c platform Linux version 6.17.0-1013-azure by user runner
# Using Python version 3.11.15 (main, Mar  3 2026, 16:10:12) [GCC 13.3.0]
#
acosSchema, = mibBuilder.importSymbols("A10-AX-MIB", "acosSchema")
ObjectIdentifier, OctetString, Integer = mibBuilder.importSymbols("ASN1", "ObjectIdentifier", "OctetString", "Integer")
NamedValues, = mibBuilder.importSymbols("ASN1-ENUMERATION", "NamedValues")
ValueRangeConstraint, ConstraintsIntersection, ValueSizeConstraint, ConstraintsUnion, SingleValueConstraint = mibBuilder.importSymbols("ASN1-REFINEMENT", "ValueRangeConstraint", "ConstraintsIntersection", "ValueSizeConstraint", "ConstraintsUnion", "SingleValueConstraint")
InetAddressType, = mibBuilder.importSymbols("INET-ADDRESS-MIB", "InetAddressType")
ModuleCompliance, NotificationGroup = mibBuilder.importSymbols("SNMPv2-CONF", "ModuleCompliance", "NotificationGroup")
Unsigned32, NotificationType, ModuleIdentity, TimeTicks, Gauge32, Bits, Integer32, MibIdentifier, Counter64, IpAddress, Counter32, iso, ObjectIdentity, MibScalar, MibTable, MibTableRow, MibTableColumn = mibBuilder.importSymbols("SNMPv2-SMI", "Unsigned32", "NotificationType", "ModuleIdentity", "TimeTicks", "Gauge32", "Bits", "Integer32", "MibIdentifier", "Counter64", "IpAddress", "Counter32", "iso", "ObjectIdentity", "MibScalar", "MibTable", "MibTableRow", "MibTableColumn")
TextualConvention, PhysAddress, DisplayString = mibBuilder.importSymbols("SNMPv2-TC", "TextualConvention", "PhysAddress", "DisplayString")
fwTcpWindowCheckModule = ModuleIdentity((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 484))
if mibBuilder.loadTexts: fwTcpWindowCheckModule.setLastUpdated('200705071327Z')
if mibBuilder.loadTexts: fwTcpWindowCheckModule.setOrganization('A10 Networks, Inc.')
tcpWindowCheck = MibIdentifier((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 484, 1))
tcpWindowCheckStatsTable = MibTable((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 484, 1, 1), )
if mibBuilder.loadTexts: tcpWindowCheckStatsTable.setStatus('current')
tcpWindowCheckStatsEntry = MibTableRow((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 484, 1, 1, 1), ).setIndexNames((0, "ACOS-FW-TCP-WINDOW-CHECK-MIB", "tcpWindowCheckStatsSlotId"))
if mibBuilder.loadTexts: tcpWindowCheckStatsEntry.setStatus('current')
tcpWindowCheckStatsSlotId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 484, 1, 1, 1, 1), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: tcpWindowCheckStatsSlotId.setStatus('current')
tcpWindowCheckStatsOutsideWindow = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 484, 1, 1, 1, 2), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: tcpWindowCheckStatsOutsideWindow.setStatus('current')
mibBuilder.exportSymbols("ACOS-FW-TCP-WINDOW-CHECK-MIB", PYSNMP_MODULE_ID=fwTcpWindowCheckModule, tcpWindowCheck=tcpWindowCheck, tcpWindowCheckStatsOutsideWindow=tcpWindowCheckStatsOutsideWindow, tcpWindowCheckStatsTable=tcpWindowCheckStatsTable, fwTcpWindowCheckModule=fwTcpWindowCheckModule, tcpWindowCheckStatsEntry=tcpWindowCheckStatsEntry, tcpWindowCheckStatsSlotId=tcpWindowCheckStatsSlotId)

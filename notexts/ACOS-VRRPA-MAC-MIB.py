#
# PySNMP MIB module ACOS-VRRPA-MAC-MIB (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/a10/ACOS-VRRPA-MAC-MIB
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
vrrpAMacModule = ModuleIdentity((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 11))
if mibBuilder.loadTexts: vrrpAMacModule.setLastUpdated('200705071327Z')
if mibBuilder.loadTexts: vrrpAMacModule.setOrganization('A10 Networks, Inc.')
mac = MibIdentifier((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 11, 1))
macOperVridMacListTable = MibTable((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 11, 1, 2), )
if mibBuilder.loadTexts: macOperVridMacListTable.setStatus('current')
macOperVridMacListEntry = MibTableRow((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 11, 1, 2, 1), ).setIndexNames((0, "ACOS-VRRPA-MAC-MIB", "macOperVridMacListSlotId"), (0, "ACOS-VRRPA-MAC-MIB", "macOperVridMacListVridMacListListId"))
if mibBuilder.loadTexts: macOperVridMacListEntry.setStatus('current')
macOperVridMacListSlotId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 11, 1, 2, 1, 1), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: macOperVridMacListSlotId.setStatus('current')
macOperVridMacListVridMacListListId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 11, 1, 2, 1, 2), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: macOperVridMacListVridMacListListId.setStatus('current')
macOperVridMacListVrid = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 11, 1, 2, 1, 3), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: macOperVridMacListVrid.setStatus('current')
macOperVridMacListMacAddress = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 11, 1, 2, 1, 4), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: macOperVridMacListMacAddress.setStatus('current')
macOperVridMacListMacWithSynCookie = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 11, 1, 2, 1, 5), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: macOperVridMacListMacWithSynCookie.setStatus('current')
mibBuilder.exportSymbols("ACOS-VRRPA-MAC-MIB", macOperVridMacListVrid=macOperVridMacListVrid, vrrpAMacModule=vrrpAMacModule, macOperVridMacListVridMacListListId=macOperVridMacListVridMacListListId, macOperVridMacListEntry=macOperVridMacListEntry, macOperVridMacListMacAddress=macOperVridMacListMacAddress, macOperVridMacListMacWithSynCookie=macOperVridMacListMacWithSynCookie, macOperVridMacListTable=macOperVridMacListTable, macOperVridMacListSlotId=macOperVridMacListSlotId, mac=mac, PYSNMP_MODULE_ID=vrrpAMacModule)

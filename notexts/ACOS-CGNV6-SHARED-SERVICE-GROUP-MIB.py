#
# PySNMP MIB module ACOS-CGNV6-SHARED-SERVICE-GROUP-MIB (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/a10/ACOS-CGNV6-SHARED-SERVICE-GROUP-MIB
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
cgnv6SharedServiceGroupModule = ModuleIdentity((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 412))
if mibBuilder.loadTexts: cgnv6SharedServiceGroupModule.setLastUpdated('200705071327Z')
if mibBuilder.loadTexts: cgnv6SharedServiceGroupModule.setOrganization('A10 Networks, Inc.')
sharedServiceGroup = MibIdentifier((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 412, 1))
sharedServiceGroupOperSharedServiceGroupListTable = MibTable((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 412, 1, 2), )
if mibBuilder.loadTexts: sharedServiceGroupOperSharedServiceGroupListTable.setStatus('current')
sharedServiceGroupOperSharedServiceGroupListEntry = MibTableRow((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 412, 1, 2, 1), ).setIndexNames((0, "ACOS-CGNV6-SHARED-SERVICE-GROUP-MIB", "sharedServiceGroupOperSharedServiceGroupListSlotId"), (0, "ACOS-CGNV6-SHARED-SERVICE-GROUP-MIB", "sharedServiceGroupOperSharedServiceGroupListSharedServiceGroupListListId"))
if mibBuilder.loadTexts: sharedServiceGroupOperSharedServiceGroupListEntry.setStatus('current')
sharedServiceGroupOperSharedServiceGroupListSlotId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 412, 1, 2, 1, 1), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: sharedServiceGroupOperSharedServiceGroupListSlotId.setStatus('current')
sharedServiceGroupOperSharedServiceGroupListSharedServiceGroupListListId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 412, 1, 2, 1, 2), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: sharedServiceGroupOperSharedServiceGroupListSharedServiceGroupListListId.setStatus('current')
sharedServiceGroupOperSharedServiceGroupListServiceGroupName = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 412, 1, 2, 1, 3), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: sharedServiceGroupOperSharedServiceGroupListServiceGroupName.setStatus('current')
mibBuilder.exportSymbols("ACOS-CGNV6-SHARED-SERVICE-GROUP-MIB", sharedServiceGroupOperSharedServiceGroupListServiceGroupName=sharedServiceGroupOperSharedServiceGroupListServiceGroupName, cgnv6SharedServiceGroupModule=cgnv6SharedServiceGroupModule, sharedServiceGroup=sharedServiceGroup, sharedServiceGroupOperSharedServiceGroupListSharedServiceGroupListListId=sharedServiceGroupOperSharedServiceGroupListSharedServiceGroupListListId, sharedServiceGroupOperSharedServiceGroupListEntry=sharedServiceGroupOperSharedServiceGroupListEntry, sharedServiceGroupOperSharedServiceGroupListTable=sharedServiceGroupOperSharedServiceGroupListTable, PYSNMP_MODULE_ID=cgnv6SharedServiceGroupModule, sharedServiceGroupOperSharedServiceGroupListSlotId=sharedServiceGroupOperSharedServiceGroupListSlotId)

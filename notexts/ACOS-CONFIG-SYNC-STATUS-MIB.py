#
# PySNMP MIB module ACOS-CONFIG-SYNC-STATUS-MIB (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/a10/ACOS-CONFIG-SYNC-STATUS-MIB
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
configSyncStatusModule = ModuleIdentity((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 170))
if mibBuilder.loadTexts: configSyncStatusModule.setLastUpdated('200705071327Z')
if mibBuilder.loadTexts: configSyncStatusModule.setOrganization('A10 Networks, Inc.')
configSyncStatus = MibIdentifier((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 170, 1))
configSyncStatusOperConfigSyncListTable = MibTable((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 170, 1, 2), )
if mibBuilder.loadTexts: configSyncStatusOperConfigSyncListTable.setStatus('current')
configSyncStatusOperConfigSyncListEntry = MibTableRow((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 170, 1, 2, 1), ).setIndexNames((0, "ACOS-CONFIG-SYNC-STATUS-MIB", "configSyncStatusOperConfigSyncListSlotId"), (0, "ACOS-CONFIG-SYNC-STATUS-MIB", "configSyncStatusOperConfigSyncListConfigSyncListListId"))
if mibBuilder.loadTexts: configSyncStatusOperConfigSyncListEntry.setStatus('current')
configSyncStatusOperConfigSyncListSlotId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 170, 1, 2, 1, 1), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: configSyncStatusOperConfigSyncListSlotId.setStatus('current')
configSyncStatusOperConfigSyncListConfigSyncListListId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 170, 1, 2, 1, 2), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: configSyncStatusOperConfigSyncListConfigSyncListListId.setStatus('current')
configSyncStatusOperConfigSyncListPartitionName = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 170, 1, 2, 1, 3), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: configSyncStatusOperConfigSyncListPartitionName.setStatus('current')
configSyncStatusOperConfigSyncListRunSyncStatus = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 170, 1, 2, 1, 4), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: configSyncStatusOperConfigSyncListRunSyncStatus.setStatus('current')
configSyncStatusOperConfigSyncListStartupSyncStatus = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 170, 1, 2, 1, 5), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: configSyncStatusOperConfigSyncListStartupSyncStatus.setStatus('current')
mibBuilder.exportSymbols("ACOS-CONFIG-SYNC-STATUS-MIB", configSyncStatusModule=configSyncStatusModule, configSyncStatusOperConfigSyncListRunSyncStatus=configSyncStatusOperConfigSyncListRunSyncStatus, configSyncStatusOperConfigSyncListEntry=configSyncStatusOperConfigSyncListEntry, configSyncStatusOperConfigSyncListPartitionName=configSyncStatusOperConfigSyncListPartitionName, PYSNMP_MODULE_ID=configSyncStatusModule, configSyncStatus=configSyncStatus, configSyncStatusOperConfigSyncListSlotId=configSyncStatusOperConfigSyncListSlotId, configSyncStatusOperConfigSyncListConfigSyncListListId=configSyncStatusOperConfigSyncListConfigSyncListListId, configSyncStatusOperConfigSyncListStartupSyncStatus=configSyncStatusOperConfigSyncListStartupSyncStatus, configSyncStatusOperConfigSyncListTable=configSyncStatusOperConfigSyncListTable)

#
# PySNMP MIB module ACOS-SLB-SSL-JA4-MIB (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/a10/ACOS-SLB-SSL-JA4-MIB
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
slbSslJa4Module = ModuleIdentity((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 315))
if mibBuilder.loadTexts: slbSslJa4Module.setLastUpdated('200705071327Z')
if mibBuilder.loadTexts: slbSslJa4Module.setOrganization('A10 Networks, Inc.')
sslJa4 = MibIdentifier((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 315, 1))
sslJa4OperRecordTable = MibTable((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 315, 1, 2), )
if mibBuilder.loadTexts: sslJa4OperRecordTable.setStatus('current')
sslJa4OperRecordEntry = MibTableRow((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 315, 1, 2, 1), ).setIndexNames((0, "ACOS-SLB-SSL-JA4-MIB", "sslJa4OperRecordSlotId"), (0, "ACOS-SLB-SSL-JA4-MIB", "sslJa4OperRecordRecordListId"))
if mibBuilder.loadTexts: sslJa4OperRecordEntry.setStatus('current')
sslJa4OperRecordSlotId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 315, 1, 2, 1, 1), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: sslJa4OperRecordSlotId.setStatus('current')
sslJa4OperRecordRecordListId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 315, 1, 2, 1, 2), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: sslJa4OperRecordRecordListId.setStatus('current')
sslJa4OperRecordAddrV4 = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 315, 1, 2, 1, 3), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: sslJa4OperRecordAddrV4.setStatus('current')
sslJa4OperRecordAddrV6 = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 315, 1, 2, 1, 4), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: sslJa4OperRecordAddrV6.setStatus('current')
sslJa4OperRecordAmount = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 315, 1, 2, 1, 5), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: sslJa4OperRecordAmount.setStatus('current')
mibBuilder.exportSymbols("ACOS-SLB-SSL-JA4-MIB", sslJa4OperRecordRecordListId=sslJa4OperRecordRecordListId, sslJa4OperRecordSlotId=sslJa4OperRecordSlotId, sslJa4=sslJa4, sslJa4OperRecordAddrV4=sslJa4OperRecordAddrV4, sslJa4OperRecordEntry=sslJa4OperRecordEntry, sslJa4OperRecordAddrV6=sslJa4OperRecordAddrV6, sslJa4OperRecordAmount=sslJa4OperRecordAmount, slbSslJa4Module=slbSslJa4Module, sslJa4OperRecordTable=sslJa4OperRecordTable, PYSNMP_MODULE_ID=slbSslJa4Module)

#
# PySNMP MIB module ACOS-PKI-CERT-STATS-MIB (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/a10/ACOS-PKI-CERT-STATS-MIB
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
pkiCertStatsModule = ModuleIdentity((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 273))
if mibBuilder.loadTexts: pkiCertStatsModule.setLastUpdated('200705071327Z')
if mibBuilder.loadTexts: pkiCertStatsModule.setOrganization('A10 Networks, Inc.')
certStats = MibIdentifier((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 273, 1))
certStatsOperTable = MibTable((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 273, 1, 2), )
if mibBuilder.loadTexts: certStatsOperTable.setStatus('current')
certStatsOperEntry = MibTableRow((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 273, 1, 2, 1), ).setIndexNames((0, "ACOS-PKI-CERT-STATS-MIB", "certStatsOperSlotId"))
if mibBuilder.loadTexts: certStatsOperEntry.setStatus('current')
certStatsOperSlotId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 273, 1, 2, 1, 1), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: certStatsOperSlotId.setStatus('current')
certStatsOperCertCount = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 273, 1, 2, 1, 2), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: certStatsOperCertCount.setStatus('current')
certStatsOperKeyCount = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 273, 1, 2, 1, 3), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: certStatsOperKeyCount.setStatus('current')
certStatsOperCaCertCount = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 273, 1, 2, 1, 4), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: certStatsOperCaCertCount.setStatus('current')
certStatsOperPartition = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 273, 1, 2, 1, 5), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: certStatsOperPartition.setStatus('current')
mibBuilder.exportSymbols("ACOS-PKI-CERT-STATS-MIB", certStatsOperSlotId=certStatsOperSlotId, certStats=certStats, certStatsOperPartition=certStatsOperPartition, certStatsOperTable=certStatsOperTable, pkiCertStatsModule=pkiCertStatsModule, certStatsOperKeyCount=certStatsOperKeyCount, certStatsOperEntry=certStatsOperEntry, PYSNMP_MODULE_ID=pkiCertStatsModule, certStatsOperCertCount=certStatsOperCertCount, certStatsOperCaCertCount=certStatsOperCaCertCount)

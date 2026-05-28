#
# PySNMP MIB module ACOS-VRRPA-COMMON-MIB (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/a10/ACOS-VRRPA-COMMON-MIB
# Produced by pysmi-1.1.12 at Thu May 28 06:54:23 2026
# On host runnervmg397c platform Linux version 6.17.0-1013-azure by user runner
# Using Python version 3.11.15 (main, Mar  3 2026, 16:10:12) [GCC 13.3.0]
#
acosSchema, = mibBuilder.importSymbols("A10-AX-MIB", "acosSchema")
OctetString, ObjectIdentifier, Integer = mibBuilder.importSymbols("ASN1", "OctetString", "ObjectIdentifier", "Integer")
NamedValues, = mibBuilder.importSymbols("ASN1-ENUMERATION", "NamedValues")
ConstraintsIntersection, SingleValueConstraint, ValueSizeConstraint, ValueRangeConstraint, ConstraintsUnion = mibBuilder.importSymbols("ASN1-REFINEMENT", "ConstraintsIntersection", "SingleValueConstraint", "ValueSizeConstraint", "ValueRangeConstraint", "ConstraintsUnion")
InetAddressType, = mibBuilder.importSymbols("INET-ADDRESS-MIB", "InetAddressType")
ModuleCompliance, NotificationGroup = mibBuilder.importSymbols("SNMPv2-CONF", "ModuleCompliance", "NotificationGroup")
ObjectIdentity, Gauge32, MibScalar, MibTable, MibTableRow, MibTableColumn, Counter32, Unsigned32, IpAddress, TimeTicks, NotificationType, Integer32, Bits, MibIdentifier, Counter64, ModuleIdentity, iso = mibBuilder.importSymbols("SNMPv2-SMI", "ObjectIdentity", "Gauge32", "MibScalar", "MibTable", "MibTableRow", "MibTableColumn", "Counter32", "Unsigned32", "IpAddress", "TimeTicks", "NotificationType", "Integer32", "Bits", "MibIdentifier", "Counter64", "ModuleIdentity", "iso")
TextualConvention, DisplayString, PhysAddress = mibBuilder.importSymbols("SNMPv2-TC", "TextualConvention", "DisplayString", "PhysAddress")
vrrpACommonModule = ModuleIdentity((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 6))
if mibBuilder.loadTexts: vrrpACommonModule.setLastUpdated('200705071327Z')
if mibBuilder.loadTexts: vrrpACommonModule.setOrganization('A10 Networks, Inc.')
if mibBuilder.loadTexts: vrrpACommonModule.setContactInfo('Address: A10 Networks, Inc.\n\t\t\t\t\t\t\t  2300 Orchard Parkway\n\t\t\t\t\t\t\t  San Jose, CA 95131\n\t\t\t\t\t\t Phone:   +1-888-822-7210 (USA/Canada)\n\t\t\t\t\t\t          +1-408-325-8676 (International)\n\t\t\t\t\t\t E-mail:  support@A10Networks.com')
if mibBuilder.loadTexts: vrrpACommonModule.setDescription('vrrpACommonModule OID for ACOS')
common = MibIdentifier((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 6, 1))
commonStatsTable = MibTable((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 6, 1, 1), )
if mibBuilder.loadTexts: commonStatsTable.setStatus('current')
if mibBuilder.loadTexts: commonStatsTable.setDescription("HA VRRP-A Global Commands from object 'vrrp-a.common'")
commonStatsEntry = MibTableRow((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 6, 1, 1, 1), ).setIndexNames((0, "ACOS-VRRPA-COMMON-MIB", "commonStatsSlotId"))
if mibBuilder.loadTexts: commonStatsEntry.setStatus('current')
if mibBuilder.loadTexts: commonStatsEntry.setDescription('The commonStats stats entry')
commonStatsSlotId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 6, 1, 1, 1, 1), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: commonStatsSlotId.setStatus('current')
if mibBuilder.loadTexts: commonStatsSlotId.setDescription('')
commonStatsVrrpCommonDummy = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 6, 1, 1, 1, 2), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: commonStatsVrrpCommonDummy.setStatus('current')
if mibBuilder.loadTexts: commonStatsVrrpCommonDummy.setDescription('vrrp_common_dummy')
mibBuilder.exportSymbols("ACOS-VRRPA-COMMON-MIB", commonStatsSlotId=commonStatsSlotId, PYSNMP_MODULE_ID=vrrpACommonModule, common=common, commonStatsVrrpCommonDummy=commonStatsVrrpCommonDummy, commonStatsTable=commonStatsTable, commonStatsEntry=commonStatsEntry, vrrpACommonModule=vrrpACommonModule)

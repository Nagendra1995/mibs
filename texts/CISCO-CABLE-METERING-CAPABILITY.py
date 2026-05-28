#
# PySNMP MIB module CISCO-CABLE-METERING-CAPABILITY (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/cisco/CISCO-CABLE-METERING-CAPABILITY
# Produced by pysmi-1.1.12 at Thu May 28 06:57:31 2026
# On host runnervmg397c platform Linux version 6.17.0-1013-azure by user runner
# Using Python version 3.11.15 (main, Mar  3 2026, 16:10:12) [GCC 13.3.0]
#
Integer, ObjectIdentifier, OctetString = mibBuilder.importSymbols("ASN1", "Integer", "ObjectIdentifier", "OctetString")
NamedValues, = mibBuilder.importSymbols("ASN1-ENUMERATION", "NamedValues")
ValueSizeConstraint, SingleValueConstraint, ConstraintsUnion, ConstraintsIntersection, ValueRangeConstraint = mibBuilder.importSymbols("ASN1-REFINEMENT", "ValueSizeConstraint", "SingleValueConstraint", "ConstraintsUnion", "ConstraintsIntersection", "ValueRangeConstraint")
ciscoAgentCapability, = mibBuilder.importSymbols("CISCO-SMI", "ciscoAgentCapability")
NotificationGroup, AgentCapabilities, ModuleCompliance = mibBuilder.importSymbols("SNMPv2-CONF", "NotificationGroup", "AgentCapabilities", "ModuleCompliance")
Integer32, IpAddress, Bits, iso, TimeTicks, Gauge32, MibScalar, MibTable, MibTableRow, MibTableColumn, ObjectIdentity, MibIdentifier, Counter64, NotificationType, Unsigned32, Counter32, ModuleIdentity = mibBuilder.importSymbols("SNMPv2-SMI", "Integer32", "IpAddress", "Bits", "iso", "TimeTicks", "Gauge32", "MibScalar", "MibTable", "MibTableRow", "MibTableColumn", "ObjectIdentity", "MibIdentifier", "Counter64", "NotificationType", "Unsigned32", "Counter32", "ModuleIdentity")
TextualConvention, DisplayString = mibBuilder.importSymbols("SNMPv2-TC", "TextualConvention", "DisplayString")
ciscoCableMeteringCapability = ModuleIdentity((1, 3, 6, 1, 4, 1, 9, 7, 582))
ciscoCableMeteringCapability.setRevisions(('2009-06-16 00:00',))

if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    if mibBuilder.loadTexts: ciscoCableMeteringCapability.setRevisionsDescriptions(('Initial version of this MIB Module.',))
if mibBuilder.loadTexts: ciscoCableMeteringCapability.setLastUpdated('200906160000Z')
if mibBuilder.loadTexts: ciscoCableMeteringCapability.setOrganization('Cisco Systems, Inc.')
if mibBuilder.loadTexts: ciscoCableMeteringCapability.setContactInfo('Cisco Systems\n            Customer Service\n\n            Postal: 170 W Tasman Drive\n            San Jose, CA  95134\n            USA\n\n            Tel: +1 800 553-NETS\n\n            E-mail: cs-ubr@cisco.com')
if mibBuilder.loadTexts: ciscoCableMeteringCapability.setDescription('Agent capabilities for CISCO-CABLE-METERING-MIB')
ciscoCableMeteringCapabilityV122R01 = AgentCapabilities((1, 3, 6, 1, 4, 1, 9, 7, 582, 1))
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoCableMeteringCapabilityV122R01 = ciscoCableMeteringCapabilityV122R01.setProductRelease('Cisco IOS 12.2S')
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoCableMeteringCapabilityV122R01 = ciscoCableMeteringCapabilityV122R01.setStatus('current')
if mibBuilder.loadTexts: ciscoCableMeteringCapabilityV122R01.setDescription('Cisco Cable Metering MIB capabilities.')
mibBuilder.exportSymbols("CISCO-CABLE-METERING-CAPABILITY", ciscoCableMeteringCapability=ciscoCableMeteringCapability, PYSNMP_MODULE_ID=ciscoCableMeteringCapability, ciscoCableMeteringCapabilityV122R01=ciscoCableMeteringCapabilityV122R01)

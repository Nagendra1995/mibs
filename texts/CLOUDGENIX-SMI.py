#
# PySNMP MIB module CLOUDGENIX-SMI (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/cloudgenix/CLOUDGENIX-SMI
# Produced by pysmi-1.1.12 at Thu May 28 06:55:42 2026
# On host runnervmg397c platform Linux version 6.17.0-1013-azure by user runner
# Using Python version 3.11.15 (main, Mar  3 2026, 16:10:12) [GCC 13.3.0]
#
ObjectIdentifier, Integer, OctetString = mibBuilder.importSymbols("ASN1", "ObjectIdentifier", "Integer", "OctetString")
NamedValues, = mibBuilder.importSymbols("ASN1-ENUMERATION", "NamedValues")
SingleValueConstraint, ConstraintsUnion, ValueRangeConstraint, ConstraintsIntersection, ValueSizeConstraint = mibBuilder.importSymbols("ASN1-REFINEMENT", "SingleValueConstraint", "ConstraintsUnion", "ValueRangeConstraint", "ConstraintsIntersection", "ValueSizeConstraint")
ObjectGroup, ModuleCompliance, NotificationGroup = mibBuilder.importSymbols("SNMPv2-CONF", "ObjectGroup", "ModuleCompliance", "NotificationGroup")
Counter32, Counter64, Integer32, Gauge32, MibIdentifier, Bits, NotificationType, Unsigned32, IpAddress, ObjectIdentity, TimeTicks, ModuleIdentity, MibScalar, MibTable, MibTableRow, MibTableColumn, iso, enterprises = mibBuilder.importSymbols("SNMPv2-SMI", "Counter32", "Counter64", "Integer32", "Gauge32", "MibIdentifier", "Bits", "NotificationType", "Unsigned32", "IpAddress", "ObjectIdentity", "TimeTicks", "ModuleIdentity", "MibScalar", "MibTable", "MibTableRow", "MibTableColumn", "iso", "enterprises")
TextualConvention, DisplayString = mibBuilder.importSymbols("SNMPv2-TC", "TextualConvention", "DisplayString")
cloudgenix = ModuleIdentity((1, 3, 6, 1, 4, 1, 50114))
cloudgenix.setRevisions(('2017-06-19 18:00',))

if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    if mibBuilder.loadTexts: cloudgenix.setRevisionsDescriptions(('Inital Revision',))
if mibBuilder.loadTexts: cloudgenix.setLastUpdated('202202241935Z')
if mibBuilder.loadTexts: cloudgenix.setOrganization('Palo Alto Networks, Inc.')
if mibBuilder.loadTexts: cloudgenix.setContactInfo('Prisma SD-WAN Support\n\n         Palo Alto Networks\n         3000 Tannery Way\n         Santa Clara, CA 95054\n         USA\n\n         Technical Support\n         N. America: +1 408 738 7799\n         EMEA: +31 20 808 4600\n         APAC: +65 3158 5600\n\n         support@paloaltonetworks.com')
if mibBuilder.loadTexts: cloudgenix.setDescription('Structure of Management Information for Prisma SD-WAN')
class CgxDegreesC(TextualConvention, Integer32):
    description = 'Units are reported on the wire in milidegrees Celsius.\n         CgxDegreesC provides a textual-convention to display Degrees\n         Celsius (C).'
    status = 'current'
    displayHint = 'd-3'

class CgxVolts(TextualConvention, Integer32):
    description = 'Units are reported on the wire in milivolts. CgxVolts provides\n         a textual-convention to display as Volts (V).'
    status = 'current'
    displayHint = 'd-3'

cgxObjects = MibIdentifier((1, 3, 6, 1, 4, 1, 50114, 1))
cgxConformance = MibIdentifier((1, 3, 6, 1, 4, 1, 50114, 2))
cgxCompliances = MibIdentifier((1, 3, 6, 1, 4, 1, 50114, 2, 1))
cloudgenixCompliance = ModuleCompliance((1, 3, 6, 1, 4, 1, 50114, 2, 1, 1)).setObjects()

if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    cloudgenixCompliance = cloudgenixCompliance.setStatus('current')
if mibBuilder.loadTexts: cloudgenixCompliance.setDescription('Compliance statement for entities which implement the Prisma\n         SD-WAN SMI MIB')
cgxGroups = MibIdentifier((1, 3, 6, 1, 4, 1, 50114, 2, 2))
cgxMgmt = ObjectIdentity((1, 3, 6, 1, 4, 1, 50114, 10))
if mibBuilder.loadTexts: cgxMgmt.setStatus('current')
if mibBuilder.loadTexts: cgxMgmt.setDescription('Root Object Identifier for Prisma SD-WAN Management-related\n         Objects')
cgxProducts = ObjectIdentity((1, 3, 6, 1, 4, 1, 50114, 11))
if mibBuilder.loadTexts: cgxProducts.setStatus('current')
if mibBuilder.loadTexts: cgxProducts.setDescription('Root Object Identifier for Prisma SD-WAN Product specific\n         Objects')
mibBuilder.exportSymbols("CLOUDGENIX-SMI", cgxConformance=cgxConformance, cgxObjects=cgxObjects, cloudgenix=cloudgenix, cgxGroups=cgxGroups, CgxDegreesC=CgxDegreesC, cgxProducts=cgxProducts, cgxMgmt=cgxMgmt, cgxCompliances=cgxCompliances, PYSNMP_MODULE_ID=cloudgenix, CgxVolts=CgxVolts, cloudgenixCompliance=cloudgenixCompliance)

#
# PySNMP MIB module ACOS-VCS-IMAGES-MIB (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/a10/ACOS-VCS-IMAGES-MIB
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
vcsImagesModule = ModuleIdentity((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 16))
if mibBuilder.loadTexts: vcsImagesModule.setLastUpdated('200705071327Z')
if mibBuilder.loadTexts: vcsImagesModule.setOrganization('A10 Networks, Inc.')
images = MibIdentifier((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 16, 1))
imagesOperImagesListTable = MibTable((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 16, 1, 2), )
if mibBuilder.loadTexts: imagesOperImagesListTable.setStatus('current')
imagesOperImagesListEntry = MibTableRow((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 16, 1, 2, 1), ).setIndexNames((0, "ACOS-VCS-IMAGES-MIB", "imagesOperImagesListSlotId"), (0, "ACOS-VCS-IMAGES-MIB", "imagesOperImagesListImagesListListId"))
if mibBuilder.loadTexts: imagesOperImagesListEntry.setStatus('current')
imagesOperImagesListSlotId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 16, 1, 2, 1, 1), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: imagesOperImagesListSlotId.setStatus('current')
imagesOperImagesListImagesListListId = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 16, 1, 2, 1, 2), Integer32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: imagesOperImagesListImagesListListId.setStatus('current')
imagesOperImagesListType = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 16, 1, 2, 1, 3), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: imagesOperImagesListType.setStatus('current')
imagesOperImagesListImagesName = MibTableColumn((1, 3, 6, 1, 4, 1, 22610, 2, 4, 8, 16, 1, 2, 1, 4), DisplayString()).setMaxAccess("readonly")
if mibBuilder.loadTexts: imagesOperImagesListImagesName.setStatus('current')
mibBuilder.exportSymbols("ACOS-VCS-IMAGES-MIB", imagesOperImagesListType=imagesOperImagesListType, PYSNMP_MODULE_ID=vcsImagesModule, vcsImagesModule=vcsImagesModule, imagesOperImagesListSlotId=imagesOperImagesListSlotId, imagesOperImagesListImagesName=imagesOperImagesListImagesName, imagesOperImagesListTable=imagesOperImagesListTable, imagesOperImagesListImagesListListId=imagesOperImagesListImagesListListId, imagesOperImagesListEntry=imagesOperImagesListEntry, images=images)
